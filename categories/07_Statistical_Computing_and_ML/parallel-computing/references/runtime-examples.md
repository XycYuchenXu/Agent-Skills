> [Skill entry](../SKILL.md) · Resolve commands and resource paths from the skill root.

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
