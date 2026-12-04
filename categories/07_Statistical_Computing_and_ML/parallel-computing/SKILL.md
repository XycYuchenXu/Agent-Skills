---
name: parallel-computing
description: 'MANDATORY / ALWAYS use when designing or accelerating compute-heavy loops, simulations, bootstraps, or batch jobs across cores/GPUs in R, Python, or C++ (RNG safety, no nested oversubscription). Triggers: parallel computing, 并行计算, 加速.'
description_zh: 多核 CPU 与集群多进程并行计算加速：利用 multiprocessing、joblib 与 MPI 实现任务的高效并行加速。 适用场景与触发词：并行计算, 多进程加速, joblib多核, 批量任务并行, 计算吞吐优化。
allowed-tools: Read Write Edit Grep Glob Bash
license: CC-BY-NC-SA-4.0
---
# Parallel Computing

Default stance: when the workload allows it, prefer a well-configured parallel design over a sequential one. The best moment to make a program parallel is *while writing it* — before the first run. That is the cheap path.

But it is not the only path. If a program has **already started running** and turns out to be slow because it is sequential where it did not need to be, it is still worth fixing — stop it, rewrite it, re-run it, and keep the improved version. See **Mid-Run Intervention** below.

This applies across languages and runtimes — Python, R, C, C++, Fortran, Julia, MATLAB, Rust, Go, Java, shell, and the build tooling around them.

Parallelism is not always warranted. The obligation is to **consider and deliberately choose**, not to always parallelize.

## Language and Runtime Coverage

The principles below are language-agnostic. When parallelism is warranted, pick the idiomatic mechanism for whichever environment you are actually in — do not force a Python- or R-shaped solution onto another language, and do not skip parallelism merely because the code is not Python or R.

| Environment | Parallel mechanisms |
|---|---|
| **Python** | `multiprocessing`, `concurrent.futures`, `joblib`, threads (I/O), `numba`/Cython, `dask` |
| **R** | `parallel` (`mclapply`/cluster), `future` + `furrr`, `RcppParallel`, `RhpcBLASctl` |
| **C / C++** | OpenMP (`#pragma omp parallel for`), `std::thread` / `std::async` / `std::jthread`, C++17 parallel algorithms (`std::execution::par`), Intel TBB, pthreads, MPI, CUDA/HIP/SYCL |
| **Fortran** | OpenMP, coarrays, MPI |
| **Julia** | `Threads.@threads`, `@spawn`/`@sync`, `pmap`/`@distributed`, `Distributed`, multi-threaded BLAS |
| **MATLAB / Octave** | `parfor`, `parfeval`, `spmd`, `gpuArray`, vectorization |
| **Rust** | `std::thread`, `rayon` (`par_iter`), `crossbeam`, `tokio` (async I/O) |
| **Go** | goroutines + `sync.WaitGroup`/channels, `errgroup` |
| **Java / JVM** | `ExecutorService`/`ForkJoinPool`, parallel streams, virtual threads |
| **Shell / CLI** | `xargs -P`, GNU `parallel`, `&` + `wait`, `make -j` |
| **GPU / accelerator** | CUDA, HIP, SYCL/oneAPI, OpenCL, Metal, `numba.cuda`, CuPy, JAX |

Also consider **parallelism you get for free at the build/tooling layer** rather than in source: `make -j`, Ninja, `cargo build --jobs`, `ccache`, parallel linkers, and compiler auto-parallelization (`-fopenmp`, `-ftree-parallelize-loops`, `-qopenmp`, PGO/auto-vectorization flags). If a task is "run this many times" or "build this", the right answer is often a driver script or build flag, not restructuring the program.

Whatever the environment, the same hard constraints apply: derive the worker count from detected cores, cap inner thread counts when a threaded library is already in use, avoid nesting parallel constructs, and make RNG reproducible per unit.

## When Parallelism Pays

Parallelize when the workload has **many independent units of work** and each unit is **expensive enough** to outweigh the coordination overhead.

Good candidates:

* Iterating a function over a large collection where iterations do not depend on each other (bootstrap, permutation tests, cross-validation folds, hyperparameter or scenario sweeps, Monte Carlo, per-subject/per-file/per-group processing).
* Repeated model fits, simulations, or resampling loops.
* Embarrassingly parallel batch work: one independent job per file, chromosome, sample, region, or parameter combination.
* Independent chains (MCMC), random restarts, or multi-start optimization.
* Large array/linear-algebra operations that an optimized library already parallelizes internally.

Poor candidates — stay sequential:

* The loop is short (roughly fewer than ~10 iterations) or each iteration is fast (sub-millisecond to low-millisecond).
* Iterations are genuinely dependent (each step needs the previous result); this is a serial algorithm, not a parallel one.
* The work is dominated by I/O on a single slow device where concurrency will not help.
* Overhead, serialization, or memory copying per task would exceed the compute saved.
* A vectorized/native-library solution already saturates the machine (see next section).

## Prefer Vectorization and Native Parallelism First

Before reaching for explicit parallel workers, check whether the operation is already parallel underneath:

* **Python**: NumPy/pandas/SciPy operations, `np.einsum`, BLAS-backed matmul, `sklearn` estimators with `n_jobs`, `polars` (multi-threaded by default), `numba`/`Cython` with parallel loops.
* **R**: vectorized base functions, `data.table` (multi-threaded), `matrixStats`, BLAS/LAPACK-backed linear algebra (`%*%`, `crossprod`, `solve`), `RcppParallel`-backed packages.

Vectorizing or relying on a threaded library is often faster and simpler than an explicit parallel loop. Reach for explicit parallelism when the unit of work is a bulky, non-vectorizable computation.

## Choosing the Parallelism Model

Match the model to the nature of the work — do not default to one tool for everything.

* **Process-based parallelism** — the safe default for CPU-bound scientific work. Workers have separate memory, so there is no GIL contention in Python and no shared-state corruption in R.
  * Python: `concurrent.futures.ProcessPoolExecutor`, `multiprocessing`, `joblib.Parallel`.
  * R: `parallel::mclapply` (fork, Unix), `parallel::parLapply`/`parSapply` with a cluster (portable, incl. Windows), `future` + `furrr`.
* **Thread-based parallelism** — use when tasks are I/O-bound (network, disk, database), when the heavy work happens inside a native library that releases the GIL/global lock, or when workers must share large read-only data cheaply.
  * Python: `concurrent.futures.ThreadPoolExecutor`. Note that pure-Python CPU-bound code will NOT speed up under threads due to the GIL.
  * R: `future` with a `multicore` plan (Unix) forks processes; use a `multisession` plan for process isolation and portability.
  * C/C++, Rust, Go, Java: threads/goroutines are the native default and scale to all cores — no GIL. Prefer a task/thread-pool abstraction (OpenMP, TBB, `rayon`, `errgroup`, `ForkJoinPool`) over hand-rolled thread management.
* **Data parallelism / SIMD and vectorization** — when the operation is a uniform computation over an array, use compiler auto-vectorization, explicit SIMD intrinsics, or a language's parallel array primitives before spawning threads. This is the cheapest win and often the largest.
* **Distributed / larger-than-memory** — use when the data or the total work does not fit one machine, or the job must persist across sessions. `dask` (Python), `future` with a cluster backend, MPI (C/C++/Fortran), Julia `Distributed`, batch schedulers (SLURM), or cloud runners.
* **GPU** — for dense array/linear-algebra/tensor workloads, a GPU can outperform CPU parallelism by a wide margin. Check availability before assuming CPU-only. (For detailed GPU guidance, defer to the GPU-focused skills.)

State the chosen model and why in a short comment, so the reasoning is not lost.

## Setting Worker Counts

Do not hardcode a worker count. Derive it from detected resources, and expose it as a parameter with a sensible default.

* Detect cores at runtime: Python `os.cpu_count()` / `joblib.cpu_count()`; R `parallel::detectCores()`; C/C++ `std::thread::hardware_concurrency()` / `omp_get_num_procs()` / `sysconf(_SC_NPROCESSORS_ONLN)`; Julia `Sys.CPU_THREADS`; Go `runtime.NumCPU()`; Java `Runtime.getRuntime().availableProcessors()`; Rust `std::thread::available_parallelism()`; shell `nproc` / `sysctl -n hw.ncpu`. Respect scheduler-provided limits (`OMP_NUM_THREADS`, `SLURM_CPUS_PER_TASK`, cgroup quotas) when present — they override raw core counts.
* Leave headroom for the OS and for the parent process. A common default is `max(1, detectCores() - 1)`; use `detectCores() - 2` when the machine must stay responsive.
* Make the count user-overridable (e.g. an `n_workers` argument or an environment variable such as `N_WORKERS`), so runs can be tuned without editing code.
* For memory-heavy tasks, cap workers by memory, not only by cores: `workers <= floor(available_RAM / per_worker_peak_RAM)`. Cores are not the only constraint.
* Never assume a machine has many cores. Code that silently spawns dozens of workers on a laptop is a bug.

## Avoid Oversubscription and Nested Parallelism

This is the most common performance-destroying mistake.

* If a threaded library (BLAS/MKL/OpenMP, `data.table`, `polars`, NumPy) is already using all cores inside each worker, launching N workers creates N x N threads. Set the thread count to 1 inside workers instead.
  * Python: set `OMP_NUM_THREADS=1`, `MKL_NUM_THREADS=1`, `OPENBLAS_NUM_THREADS=1` (and `NUMEXPR_NUM_THREADS=1`) **before** importing NumPy, or via the environment at launch.
  * R: set `RhpcBLASctl::blas_set_num_threads(1)` inside workers, and prefer `data.table`'s single-threaded mode when already parallelizing outside.
  * C/C++/Fortran: use `omp_set_num_threads(1)` (or `num_threads(1)` clauses) inside the inner region, or build the linked BLAS/LAPACK single-threaded (e.g. sequential MKL/OpenBLAS) when you parallelize at the outer level.
  * Julia: `BLAS.set_num_threads(1)` inside workers when parallelizing with `@threads`/`@distributed`.
  * Any environment: the env vars `OMP_NUM_THREADS`, `MKL_NUM_THREADS`, `OPENBLAS_NUM_THREADS`, `NUMEXPR_NUM_THREADS`, `VECLIB_MAXIMUM_THREADS` (macOS Accelerate) are honored broadly — set them at launch for the whole job when unsure.
* Do not nest parallel constructs (a parallel loop whose body itself launches a parallel loop/pool). Parallelize at exactly one level — usually the outermost coarse-grained one.
* Be careful combining process parallelism with a library that itself spawns processes (e.g. `xgboost`/`lightgbm` `n_jobs`, `caret`/`tidymodels` internal resampling).
* Match the outer worker count so that `outer_workers x inner_threads ~= physical cores`.

## Reproducibility

Parallel execution makes RNG behavior subtle. Handle it explicitly — silent non-reproducibility is a serious defect in scientific code.

* **Give each unit its own deterministic seed.** Prefer per-task seed streams over a single global seed.
  * Python: pass a `seed` per task; use `numpy.random.default_rng(seed)` and spawn independent child generators (`SeedSequence`), never rely on shared global `np.random` state across processes. `joblib`/`multiprocessing` do not share RNG state, so each worker must seed itself.
  * R: use `future` with a seeded plan (e.g. `plan(multisession)` plus `furrr_options(seed = TRUE)`) or `parallel::clusterSetRNGStream(cl, seed)` for `parLapply` clusters. For `mclapply`, set `mc.set.seed = TRUE` and pass an explicit per-iteration seed.
  * Compiled / other languages: never share one global RNG across threads. Give each thread/rank its own generator seeded from a base seed plus the thread id (or use a counter-based/stream RNG: C++ `std::mt19937` per thread, `std::philox`/`std::ranlux`; Julia `default_rng`/per-thread RNG; NumPy-style `SeedSequence` from C). For MPI, seed from `base_seed + rank`. For CUDA, use `curand` with a per-thread/per-block stream derived from a counter.
* Avoid drawing random numbers in a shared/global scope when tasks run concurrently; draw them from a per-task generator instead.
* Record the seed (and worker count) in the output or logs so a run can be reproduced exactly.
* Verify: rerun the same configuration twice and confirm identical results before trusting a parallel pipeline.

## Correctness and Safety

* Ensure tasks are truly independent: no shared mutable state, no write-write races on the same file or object.
* Make workers return results rather than mutate shared memory; collect outputs and combine in the parent.
* For file outputs, write to distinct per-task paths (or stage then merge) to avoid collisions.
* Handle worker errors explicitly: a failed task should be surfaced, not silently dropped. Use `try`/`except` (Python) or `tryCatch`/`purrr::safely` (R) so one bad unit does not abort or silently skip the whole run.
* Guarantee cleanup: close pools/executors/clusters (`with` in Python, `parallel::stopCluster` / `plan(sequential)` in R).
* Keep memory in check: process-based workers each hold their own copy of large objects. For large data, prefer chunking, memory-mapped/`zarr`/`hdf5` inputs, or fork-based workers that share read-only memory (Unix `mclapply`).

## Interface Design

* Write the parallel-ready version directly, but keep it readable: isolate the per-unit work in a small pure function, then map it over the units. This makes the sequential and parallel versions share the same core logic.
* Provide a switch to run sequentially (e.g. `n_workers = 1`) for debugging and for comparing correctness.
* Do not parallelize speculatively in code that must stay trivially debuggable; make the tradeoff explicit instead.

## Python Quick Reference

```python
import os
from concurrent.futures import ProcessPoolExecutor

def work(item, seed):
    import numpy as np            # import inside worker for a clean env
    rng = np.random.default_rng(seed)
    ...
    return result

if __name__ == "__main__":        # required on Windows/macOS spawn
    n = max(1, (os.cpu_count() or 1) - 1)
    os.environ.setdefault("OMP_NUM_THREADS", "1")   # before heavy libs
    with ProcessPoolExecutor(max_workers=n) as ex:
        results = list(ex.map(work, items, range(len(items))))
```

Prefer `joblib.Parallel(n_jobs=n, prefer="processes")` for scientific loops and `n_jobs` on sklearn estimators; use `ThreadPoolExecutor` only for I/O-bound work.

## R Quick Reference

```r
library(future)
library(furrr)

n <- max(1L, parallel::detectCores() - 1L)
plan(multisession, workers = n)          # portable; multicore is Unix-only
on.exit(plan(sequential), add = TRUE)    # always restore

results <- future_map2(
  items, seq_along(items),
  function(item, seed) work(item, seed),
  .options = furrr_options(seed = TRUE)  # per-task reproducible RNG
)
```

For base R without `future`, use `parallel::mclapply(items, work, mc.cores = n, mc.set.seed = TRUE)` on Unix, or build a `makeCluster(n)` + `clusterSetRNGStream()` + `parLapply()` cluster for cross-platform code. Remember to `stopCluster()`.

## C / C++ Quick Reference

OpenMP is usually the lowest-friction route for loop-level parallelism:

```c
#include <omp.h>
#include <stdlib.h>

int n = omp_get_num_procs();
// Leave headroom and respect any scheduler cap:
const char *env = getenv("OMP_NUM_THREADS");
if (env) n = atoi(env); else n = n > 1 ? n - 1 : 1;
omp_set_num_threads(n);

#pragma omp parallel for schedule(dynamic)
for (long i = 0; i < n_items; ++i) {
    result[i] = work(item[i], base_seed + i);   // per-iteration RNG stream
}
```

Compile with `-fopenmp` (GCC/Clang) or `-qopenmp`/`/openmp` (Intel/MSVC) and `-O2`/`-O3`. Notes:

* Declare loop counters as signed `long`/`long long` so OpenMP accepts the canonical form; keep the body free of loop-carried dependencies.
* Use `schedule(dynamic)` for uneven per-iteration cost, `schedule(static)` for uniform cost, and `reduction(...)` for shared accumulators instead of manual locking.
* `std::thread`/`std::async`/`std::jthread` or C++17 `std::execution::par` are the standard-library alternatives; TBB provides a richer task graph.
* Compilers can auto-parallelize: `-ftree-parallelize-loops=N` (GCC), `-fopenmp-simd`, auto-vectorization (`-march=native -O3`). Check the vectorization/parallelization report before hand-writing threads.

## Other Languages (brief)

* **Julia**: `Threads.@threads for` / `Threads.@spawn`, run with `julia -t N` (or `JULIA_NUM_THREADS=N`); `pmap`/`@distributed` for multi-process. Call `BLAS.set_num_threads(1)` if you also thread the outer loop.
* **Rust**: `rayon` — `items.par_iter().map(...).collect()`; `std::thread` + channels for coarse tasks; `tokio` only for async I/O.
* **Go**: goroutines with a bounded worker pool and `sync.WaitGroup` or `errgroup`; set `runtime.GOMAXPROCS(n)`. Do not spawn one unbounded goroutine per item.
* **Java/JVM**: `ExecutorService`/`ForkJoinPool` with a fixed pool, or parallel streams. Size pools from `availableProcessors()`; avoid the common pool for blocking work.
* **MATLAB/Octave**: `parfor` for independent loop iterations (draw random numbers with per-iteration streams), `parfeval` for asynchronous tasks, `spmd` for communicating workers; start the pool with `parpool(N)`.
* **Shell / CLI**: `find ... -print0 | xargs -0 -P "$N" -n1 cmd` or GNU `parallel -j "$N"`; `&` + `wait` for a handful of jobs. `make -j"$N"` / `ninja` for parallel builds. Bound the parallelism explicitly — unbounded fan-out is a classic mistake.

## Mid-Run Intervention

Writing it parallel up front is cheapest. But a program that is already running and visibly slow deserves the same analysis — do not let a sequential run finish "just because it started". The cost of a long sequential run is paid in wall-clock time that a parallel rewrite would have recovered.

### When to intervene

Intervene when **all** of the following hold:

* The program is running and is expected to remain slow — long enough that stopping and rewriting still finishes sooner than waiting.
* It is plausibly a parallelism candidate: many independent units (iterations, files, samples, groups, parameter combinations), or a vectorizable/native-parallel inner operation. Check against **When Parallelism Pays** above.
* The rewrite is bounded: a loop restructure, a `*apply` → `future`/`parallel` swap, a `for` → OpenMP pragma, a driver script instead of an in-process loop. Not an architectural redesign.
* **No work already done would be lost.** This is the gating condition — see below.

### The abort condition — check before stopping anything

Do **not** kill a run that has already produced meaningful non-reproducible work unless that work is checkpointed. Before stopping, confirm:

* The run is restartable — its outputs are checkpointed, or a partial re-run is acceptable, or it writes to per-unit files that persist.
* The remaining work is a large enough fraction of the total that re-running from the start is still a net win. If the run is 90% done and only the tail remains, let it finish; a rewrite pays off against *remaining* work, not total work.
* Nothing irreversible happens mid-run (large downloads, one-shot external API budgets, costly side effects already spent).
* The process can be stopped cleanly — child processes, worker pools, temp files, and locks are cleaned up, and no partial output will be mistaken for a complete one.

If any of these fail — especially the checkpoint one — **do not abort**. Note the improvement, let the run finish, and apply the parallel version to the next execution instead.

### When to ask the user first

If the run is long, or its cost is not the user's to casually discard (cluster allocation, paid API quota, an overnight job), say what you found and what you propose before killing it. Stopping a run the user started is a destructive action; get consent unless the user has clearly delegated that decision. If they decline, apply the parallel rewrite to the next run rather than to this one.

When you do stop it, stop it cleanly and say plainly that you stopped it and why — never let a kill look like a crash.

### The rewrite

Apply the ordinary guidance in this skill to the existing program: choose the idiomatic mechanism for its language, derive the worker count from detected cores, cap inner threads, keep RNG per-unit reproducible, and confirm independence of the work units. Preserve the program's existing semantics — same inputs, same outputs, same seeding behavior. Add the `n_workers`/sequential switch described in **Interface Design** so the parallel path can be turned off for debugging.

### Persist the parallel version as the new default

This is the part that makes the intervention worth more than one run. **Save the parallel version back to the program's source file** so that the next execution is parallel with no further action:

* Overwrite the original script/module, or add the parallel path as the default branch — do not leave the improvement in a scratch file or a one-off command.
* Keep the change scoped to making it parallel (plus the worker-count parameter). Do not bundle unrelated refactors.
* Leave the sequential path reachable (via the switch or `n_workers = 1`) rather than deleting it.
* If the file is under version control, this is a normal edit — the parallel version becomes the committed default.

Per the `incremental-verification` skill, after the rewrite re-run only what the change invalidated; do not restart the whole pipeline for confirmation.

## Post-Implementation Check

Before finalizing code that involves (or could involve) parallel execution:

1. Confirm the workload has many independent, non-trivial units — otherwise sequential (or vectorized) is the correct choice.
2. Confirm vectorized/native-library parallelism was considered before explicit workers.
3. Confirm the mechanism is idiomatic for the language at hand (processes, threads/OpenMP, goroutines, `parfor`, `rayon`, `xargs -P`, build flags, …), not a Python- or R-shaped solution forced onto it.
4. Confirm the worker/thread count is derived from detected cores/memory (and any scheduler cap) and is user-overridable, not hardcoded.
5. Confirm inner thread counts are capped to 1 when a threaded library is in use (no oversubscription).
6. Confirm parallel constructs are not nested.
7. Confirm RNG is seeded per unit and the run is reproducible; verify by rerunning.
8. Confirm tasks are independent, outputs do not collide, errors are surfaced, and pools/clusters/threads are cleaned up.
9. Confirm the code degrades cleanly to sequential (1 worker/thread) and still produces correct results.

When the work was a **mid-run intervention** rather than a fresh write, additionally confirm:

10. Confirm the run was stopped cleanly (children, pools, temp files, locks), and that no partial output can be mistaken for a complete result.
11. Confirm no completed work was discarded — the run was restartable, or the remaining-work fraction justified starting over.
12. Confirm the parallel version was saved to the program's source as the default, with the sequential path still reachable, and that its semantics match the original (same inputs, outputs, seeding).
