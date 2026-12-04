---
name: theory-paper-writing
description: 'MANDATORY / ALWAYS use when writing Theoretical ML/Statistics papers (COLT, NeurIPS Theory, Annals): definition-assumption-theorem pipelines, proof sketches, sample/regret bounds, appendix roadmap. Triggers: theory paper, COLT, 理论论文写作, 泛化界, 收敛性.'
description_zh: 理论论文写作 理论推导 泛化误差界 收敛性证明 样本复杂度 极小极大下界
tags:
- Theoretical CS
- Machine Learning Theory
- COLT
- STOC
- FOCS
- Mathematics
- Proofs
version: 1.0.0
license: CC-BY-NC-SA-4.0
---
# Theoretical ML & Computer Science Paper Writing Guide (COLT / ALT / STOC)

Structural blueprint and mathematical rigor standards for papers in learning theory and theoretical computer science.

## 1. Canonical Paper Flow

Theoretical papers have a strict mathematical narrative:
1. **Introduction**: Conceptual motivation, informal statement of main results (informal theorem box), intuitive discussion of implications.
2. **Related Work & Technical Novelty**: Highlight the exact barrier in previous proofs that prevented this result (e.g., previous bounds incurred exponential dependence on dimension $d$, whereas our analysis achieves $\tilde{\mathcal{O}}(\sqrt{d})$).
3. **Problem Formulation & Notation**:
   - Input/output spaces $\mathcal{X}, \mathcal{Y}$, hypothesis class $\mathcal{H}$, loss function $\ell(\cdot, \cdot)$.
   - Clarify notation table if complex ($\|\cdot\|_2$, spectral norm $\|\cdot\|_{\sigma}$, sub-Gaussian norm $\|\cdot\|_{\psi_2}$).
4. **Assumptions**: Explicitly list each assumption, discuss whether it is standard (e.g., $L$-Lipschitz continuity, $\mu$-strong convexity), and provide toy counterexamples if weakened.
5. **Main Theorems & Corollaries**: Formal, non-vacuous mathematical statements with complete quantifier ordering ($\forall \epsilon > 0, \exists N_0$ such that...).
6. **Proof Sketches (Crucial!)**: 1-2 pages explaining the key intuition, decomposition lemma, and where the new technical machinery enters.
7. **Empirical Toy Validation (Optional)**: Synthetic experiments confirming the asymptotic scaling rate (e.g., log-log plots verifying $\mathcal{O}(1/\sqrt{T})$ convergence).
8. **Appendix**: The exhaustive, fully detailed proof.

## 2. Standard Theoretical Guarantees

### 2.1 Generalization & Sample Complexity
- Rademacher complexity / VC dimension bounds:
  $$\mathbb{E}[R(h) - \hat{R}_S(h)] \le 2\mathcal{R}_n(\mathcal{H}) + \sqrt{\frac{\log(2/\delta)}{2n}}$$
- High-probability uniform convergence with explicit failure probability $\delta \in (0, 1)$.

### 2.2 Optimization & Convergence Rates
- Convex / Non-convex convergence:
  - Strongly convex & smooth: Linear convergence $\|x_t - x^*\|^2 \le (1 - \mu/L)^t \|x_0 - x^*\|^2$.
  - Non-convex with Polyak-Łojasiewicz (PL) condition.
  - Stochastic Gradient Descent (SGD) with variance $\sigma^2$: $\mathcal{O}(1/\sqrt{T})$ or $\mathcal{O}(1/T)$.

### 2.3 Online Learning & Regret Bounds
- Regret definition: $\text{Regret}_T = \sum_{t=1}^T f_t(x_t) - \min_{x^* \in \mathcal{X}} \sum_{t=1}^T f_t(x^*)$.
- Distinguish between adversarial bandits ($\tilde{\mathcal{O}}(\sqrt{KT})$) and stochastic bandits ($\mathcal{O}(\log T / \Delta)$).

### 2.4 Minimax Lower Bounds
- Matching upper bounds with lower bounds via Information-Theoretic techniques:
  - Fano's Inequality
  - Le Cam's Two-Point Method
  - Assouad's Lemma

## 3. Organizing the Appendix
Never dump unstructured proofs into the appendix. Organize with:
- **Appendix Overview & Proof Dependency Graph**: A flowchart or table showing which lemmas feed into which theorems.
- **Auxiliary Lemmas**: Concentration inequalities, linear algebra facts, matrix calculus identities.
- **Section-by-Section Proofs**: Proof of Theorem 1, Proof of Lemma 2, etc., clearly cross-referenced.
