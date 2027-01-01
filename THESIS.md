# The Strategic Architecture of Cosmic Sociology: A Game-Theoretic Treatise on Survival, Relativistic Information Asymmetry, and Phase Transitions in Interstellar Civilization Dynamics

> **Core Thesis Statement**
> Starting strictly from two axioms—**(A1) Lexicographic Primacy of Survival** and **(A2) Unbounded Aspirational Expansion under Finite Matter-Energy**—embedded in relativistic spacetime ($`v \le c`$), we prove that the classical *Dark Forest Equilibrium* (silent concealment followed by immediate preemptive annihilation) is **not** a universal law of the cosmos, but rather **one phase inside a sharply partitioned strategic phase space**. The macroscopic sociology of interstellar civilizations bifurcates across **seven distinct dynamical regimes**—*Pure Dark Forest*, *Quiet / Flash-Deterred Forest*, *Relativistic Local Federation*, *Cosmic Mutually Assured Destruction (MAD — Armed Peace)*, *Deterrent Coexistence ($`C+D+S`$) & Mutation-Stabilized Heteroclinic Cycles*, *Grabby Singleton Hegemony*, and *Weaponized-Commons Mutual Extinction*—controlled by four dimensionless physical-strategic order parameters: relativistic epistemic drift ($`\kappa = \lambda d/c`$), offense-defense asymmetry ($`p_k, \pi_{\text{ret}}`$), strike-flash observability ($`\xi_{\text{flash}}`$), and resource-scarcity collision hazard ($`\phi`$).

---

## Abstract & Architectural Overview

In 2008, Liu Cixin proposed *Cosmic Sociology* as a deductive discipline resting on two axioms—that survival is every civilization's primary need, and that civilizations continuously grow while total cosmic matter remains finite—and heuristically argued that two auxiliary mechanisms (the *Chain of Suspicion* and *Technological Explosion*) force the cosmos into a silent, predatory "Dark Forest." Formalizing this thesis with modern game theory reveals four deep structural realities that informal accounts miss:

1. **Exact Epistemic & Risk-Dominance Thresholds:** Relativistic light-speed latency destroys common knowledge via Rubinstein's Electronic Mail mechanism, *but only when preemption is risk-dominant*; sufficiently credible mutual deterrence breaks the collapse even in the infinite survival-stake limit ($`L \to \infty`$).
2. **Scale-Invariant Relativistic Reciprocity Horizon:** In a survival-scaled repeated game under strict Axiom 1 ($`L \to \infty`$), relativistic latency and stochastic technological leaps impose a finite, closed-form **Critical Cooperation Radius $`d_{\text{coop}}^{*,\text{A1}}`$**, inside which credible reciprocal deterrence sustains local federation and outside which it fails.
3. **Endogenous Evolutionary Ecology:** When *Cooperators ($`C`$)*, *Hiders ($`H`$)*, *Dark Forest Hunters ($`D`$)*, and *Deterrent Sentinels ($`S`$)* compete under state-dependent strike-flash exposure, the resulting nonlinear replicator ecology exhibits sharp phase transitions across Pure Dark Forest, Flash-Deterred Quiet Forest, Cosmic MAD Armed Peace ($`S+D`$), attracting heteroclinic cycles ($`S \to C \to D \to S`$, stabilized into constant-period waves by $`\mu > 0`$), and post-Hopf 3-strategy **Deterrent Coexistence ($`C+D+S`$)** in which a $`2.2\%`$ Hunter minority remains mathematically essential to restrain free-riding disarmament.
4. **Impossibility, Escape Hatches & True Post-Scarcity Bistability:** Relaxing Axiom 2 (transitioning to bounded/intensive growth) is the *only* escape that resolves long-run physical resource crowding for $`N \ge 2`$ civilizations; yet even in post-scarcity ($`\phi = 0.002`$), any positive active-broadcast upkeep cost ($`c_C > 0`$) makes both $`C`$ and $`H`$ strict Maynard Smith ESSs, locking **`96.39%`** of the continuous 2D simplex interior permanently into radio silence at $`\mu = 0`$ (and `100%` of interior states whenever initial legacy Hunters exceed `4.35%`)—whereas zero-cost broadcasting ($`c_C = 0`$) fails the second-order ESS condition and yields only finite-time metastable suppression.

All solvers, simulations, tests, and data are reproducible with zero external Python packages from [game_solvers.py](src/game_solvers.py), [evolutionary_dynamics.py](src/evolutionary_dynamics.py), [cosmic_abm.py](src/cosmic_abm.py), and [run_experiments.py](src/run_experiments.py).

```mermaid
flowchart TD
    A1["Axiom 1: Lexicographic Survival Primacy (L -> inf)"] --> CG["Relativistic Cosmic Game Gamma(N, c, M_total, lambda)"]
    A2["Axiom 2: Unbounded Aspirational Growth vs. Finite Matter-Energy"] --> CG
    Phys["Relativistic Causality (v <= c, Latency tau = d/c)"] --> CG

    CG --> T2["Ch. 2: Risk-Dominant Email Collapse & Skellam/Bessel Commitment"]
    CG --> T3["Ch. 3: Axiom-1 Cooperation Horizon d_coop*^{A1} (L -> inf)"]
    CG --> T4["Ch. 4: Cosmic MAD & Swordholder Cliff pi_ret*"]
    CG --> T5["Ch. 5: Great Silence Weibull Law & Clamped Mask-Off"]

    T2 --> EGT["Ch. 6: 4-Strategy QRE Replicator Ecology on Delta^3"]
    T3 --> EGT
    T4 --> EGT
    T5 --> EGT

    EGT --> R1["Regime I: Pure Dark Forest (D ESS)"]
    EGT --> R2["Regime II: Quiet / Flash-Deterred Forest (H + D / C + H + D)"]
    EGT --> R3["Regime III: Cosmic MAD Armed Peace (S + 7% D)"]
    EGT --> R4["Regime IV: Heteroclinic / Cyclic Eras (S -> C -> D -> S)"]
    EGT --> R5["Regime V: Post-Hopf Deterrent Coexistence (C + D + S) & Local d <= d_coop*"]
    CG --> R6["Ch. 7: Impact-Local Relativistic ABM, Grabby Hegemony & Commons Collapse"]
    R6 --> MD["Ch. 8-9: Impossibility, Escape Hatches, True ESS Bistability & SETI/METI"]
```

---

## Chapter 1: Axiomatic Foundations & Physical Embedding of the Cosmic Game

### 1.1 Primitive Objects of the Relativistic Cosmic Game

We define the **Relativistic Cosmic Game** as an 8-tuple:

```math
\Gamma = \langle \mathcal{N}, \mathcal{M}, c, M_{\text{total}}, \Theta, \mathcal{A}, \mathcal{I}, \succ \rangle
```

where:
- $`\mathcal{N}(t) = \{1, 2, \dots, N(t)\}`$ is the set of extant technological civilizations at coordinate time $`t \ge 0`$, located at spatial positions $`\mathbf{x}_i \in \mathcal{M} \subseteq \mathbb{R}^3`$ with pairwise distances $`d_{ij} = \|\mathbf{x}_i - \mathbf{x}_j\|`$.
- $`c > 0`$ is the invariant relativistic causal speed bound. One-way signal transit takes $`\tau_{ij} = d_{ij}/c`$; round-trip causal verification takes $`2\tau_{ij} = 2d_{ij}/c`$. Physical strike payloads travel at $`v_s \le c`$ (transit time $`\tau^s_{ij} = d_{ij}/v_s \ge \tau_{ij}`$).
- $`M_{\text{total}} \in (0, \infty)`$ is the finite accessible matter-energy endowment inside a causally connected domain $`\Omega`$ (e.g., gravitationally bound galactic group or de Sitter horizon $`R_H = c/H_0`$).
- $`\Theta = \prod_i \Theta_i`$ is the private type space (intent, technological tier $`K_i(t)`$, and deterrence resolve); $`\mathcal{A}_i`$ is civilization $`i`$'s action space; and $`\mathcal{I}_i(t)`$ is restricted strictly to events in $`i`$'s past light cone $`J^-(\mathbf{x}_i, t) = \{(\mathbf{x}, t') : t' \le t - \|\mathbf{x} - \mathbf{x}_i\|/c\}`$.

### 1.2 Formalization of Axiom 1: Separable Catastrophe Representation

Let an outcome for civilization $`i`$ be $`(S_i, W_i) \in \{0, 1\} \times \mathbb{R}`$, where $`S_i = 1`$ denotes survival, $`S_i = 0`$ denotes extinction, and $`W_i`$ denotes bounded net non-survival welfare (cooperative surplus, resource capture, minus upfront action or upkeep outlays, $`|W_i| \le \bar{W} < \infty`$).

> **Axiom 1 (Lexicographic Primacy of Survival).** For any two lotteries $`p, q`$ over $`(S_i, W_i)`$ with extinction probabilities $`q_p = \mathbb{P}_p(S_i = 0)`$ and $`q_q = \mathbb{P}_q(S_i = 0)`$, civilization $`i`$'s preference relation $`\succ_i`$ orders lotteries lexicographically on $`(\mathbb{P}(S_i = 1), \mathbb{E}[W_i])`$:
>
> ```math
> p \succ_i q \iff \mathbb{P}_p(S_i = 1) > \mathbb{P}_q(S_i = 1), \quad \text{or} \quad \Big[\mathbb{P}_p(S_i = 1) = \mathbb{P}_q(S_i = 1) > 0 \;\wedge\; \mathbb{E}_p[W_i] > \mathbb{E}_q[W_i]\Big],
> ```
>
> with indifference ($`p \sim_i q`$) whenever both lotteries incur certain extinction ($`\mathbb{P}_p(S_i = 1) = \mathbb{P}_q(S_i = 1) = 0`$).

To retain exact algebraic consistency across Chapters 1–8—where upfront strike costs ($`-c_s`$), deterrence upkeep ($`-c_d`$), and broadcast upkeep ($`-c_C`$) are physically incurred *ex ante* regardless of terminal survival—we adopt the **separable catastrophe utility representation**:

```math
u_i(S_i, W_i; L) = W_i - (1 - S_i)\,L, \qquad \mathbb{E}_p[u_i] = \mathbb{E}_p[W_i] - q_p\,L.
```

**Lemma 1.1 (Asymptotic Lexicographic Equivalence).** *For any finite lottery set $`\mathcal{L}`$ with bounded expected welfare $`|\mathbb{E}_p[W_i]| \le \bar{W} < \infty`$ and $`\mathbb{P}_p(S_i=1) > 0`$ on tied lotteries, there exists $`L^* < \infty`$ such that for all $`L > L^*`$, maximizing $`\mathbb{E}_p[u_i(S_i, W_i; L)] = \mathbb{E}_p[W_i] - q_p L`$ induces the exact same preference ranking over $`\mathcal{L}`$ as Axiom 1.*

*Proof.* For any $`p, r \in \mathcal{L}`$ with $`q_p < q_r`$, we have $`\mathbb{E}_p[u_i] - \mathbb{E}_r[u_i] = (\mathbb{E}_p[W_i] - \mathbb{E}_r[W_i]) + (q_r - q_p) L > 0`$ for all $`L > \frac{2\bar{W}}{q_r - q_p}`$. Setting $`L^* = \max_{q_p \neq q_r} \frac{2\bar{W}}{|q_r - q_p|} < \infty`$ guarantees strict agreement whenever survival probabilities differ; when $`q_p = q_r < 1`$, the $`-q L`$ terms cancel identically and $`\mathbb{E}_p[u_i] > \mathbb{E}_r[u_i] \iff \mathbb{E}_p[W_i] > \mathbb{E}_r[W_i]`$. $`\blacksquare`$

### 1.3 Formalization of Axiom 2: Unbounded Aspirational Growth & Rivalrous Scarcity

> **Axiom 2 (Unbounded Aspirational Growth vs. Finite Matter-Energy).** Unconstrained resource demand of every surviving civilization $`i`$ grows exponentially as $`R_i'(t) = g_i R_i(t)`$ with $`g_i > 0, R_i(0) > 0`$, whereas total realized consumption inside $`\Omega`$ is strictly bounded by $`\sum_{i \in \mathcal{N}(t)} R_i^{\text{real}}(t) \le M_{\text{total}} < \infty`$. A solitary civilization ($`N = 1`$) reaching $`M_{\text{total}}`$ saturates peacefully at $`R_1^{\text{real}}(t) = M_{\text{total}}`$, whereas for $`N \ge 2`$ civilizations, saturation converts further expansion into rivalrous zero-sum expropriation.

**Lemma 1.2 (Finite-Horizon Scarcity Collision Bounds).** *For any $`N \ge 2`$ civilizations with unconstrained exponential demand $`R_i'(t) = g_i R_i(t)`$, initial demands $`R_i(0) > 0`$ summing to $`R_0 = \sum_i R_i(0) < M_{\text{total}}`$, and growth rates $`g_i \in [g_{\min}, g_{\max}]`$ ($`g_{\min} > 0`$), unconstrained demands collide with $`M_{\text{total}}`$ at a unique finite horizon $`t^* < \infty`$ bounded by:*

```math
\frac{1}{g_{\max}} \ln\!\left(\frac{M_{\text{total}}}{R_0}\right) \;\le\; t^* \;\le\; \frac{1}{g_{\min}} \ln\!\left(\frac{M_{\text{total}}}{R_0}\right).
```

*(Remark: If Axiom 2 is stated more weakly as a lower inequality $`R_i'(t) \ge g_i R_i(t)`$, only the upper bound $`t^* \le \frac{1}{g_{\min}}\ln(M_{\text{total}}/R_0)`$ holds.)*

*Proof.* Define $`F(t) = \sum_{i=1}^N R_i(0) e^{g_i t} - M_{\text{total}}`$. Since $`F(0) = R_0 - M_{\text{total}} < 0`$, $`F'(t) > 0`$, and $`\lim_{t \to \infty} F(t) = +\infty`$, there is a unique root $`t^* > 0`$. Because $`R_0 e^{g_{\min} t} \le \sum_i R_i(0) e^{g_i t} \le R_0 e^{g_{\max} t}`$ for all $`t \ge 0`$, evaluating at $`t^*`$ and taking logarithms establishes both bounds. $`\blacksquare`$

| Growth Regime ($`M_{\text{total}} = 10^{12}`$, $`R(0) = [1.0, 2.0, 0.5]`$) | Growth Rates $`g_i`$ ($`\text{yr}^{-1}`$) | Lower Bound $`t_{\min}`$ (yr) | Exact Collision $`t^*`$ (yr) | Upper Bound $`t_{\max}`$ (yr) |
| :--- | :---: | :---: | :---: | :---: |
| Slow Sustainment (0.1% annual growth) | $`[0.0010, 0.0015, 0.0008]`$ | 17,585.51 | **17,958.54** | 32,972.82 |
| Galactic Sector Baseline (1% annual growth) | $`[0.010, 0.012, 0.008]`$ | 2,198.19 | **2,244.35** | 3,297.28 |
| Rapid Kardashev Takeoff (2% annual growth) | $`[0.020, 0.015, 0.025]`$ | 1,055.13 | **1,132.69** | 1,758.55 |

*Table 1.1: Exact roots of Lemma 1.2 solved in [game_solvers.py](src/game_solvers.py). Even a $`3 \times 10^{11}`$-fold initial cosmic endowment saturates within $`1{,}133`$–$`17{,}959`$ years.*

---

## Chapter 2: The Baseline Cosmic Game — Risk-Dominant Suspicion & Technological Singularities

### 2.1 The Symmetric Cosmic Stage Game (Consistent Retaliation Accounting)

Consider two symmetric civilizations upon mutual detection choosing simultaneously between **Peace ($`P`$)** and **Preemptive Strike ($`K`$)** under the separable utility $`u = W - (1 - S) L`$:
- Under $`(P, P)`$: cooperative gain $`+g`$, future Axiom 2/tech-leap betrayal hazard $`\phi \in [0, 1)`$: $`U_1(P, P) = g - \phi L`$.
- Under $`(K, P)`$: upfront strike cost $`-c_s`$; attacker survives independent hazards of third-party strike exposure ($`q_{\text{exp}}`$), target's automated dead-man's switch ($`\pi_{\text{ret}}`$), and survivor retaliation on a miss ($`(1 - p_k) r_0`$):

  $`\displaystyle Q_1(K, P) = 1 - (1 - q_{\text{exp}})(1 - \pi_{\text{ret}})\big(1 - (1 - p_k) r_0\big), \qquad U_1(K, P) = -c_s - Q_1(K, P)\,L.`$

- Under $`(P, K)`$: peaceful defender suffers incoming first strike: $`U_1(P, K) = -p_k L`$.
- Under $`(K, K)`$: simultaneous relativistic launch incurs incoming direct strike mortality $`p_{\text{sim}} \le p_k`$, own strike exposure $`q_{\text{exp}}`$, **and** target's automated dead-man's switch $`\pi_{\text{ret}}`$ (triggered independently upon impact, ensuring $`Q_1(K, K) \ge Q_1(K, P)`$ whenever $`p_{\text{sim}} \ge (1 - p_k) r_0`$):

  $`\displaystyle Q_1(K, K) = 1 - (1 - p_{\text{sim}})(1 - q_{\text{exp}})(1 - \pi_{\text{ret}}), \qquad U_1(K, K) = -c_s - Q_1(K, K)\,L.`$

> [!IMPORTANT]
> **Preemption Advantage Requirement:** If simultaneous launch offers zero counterforce or timing preemption ($`p_{\text{sim}} = p_k`$), then $`Q_1(K, K) \ge p_k = Q_1(P, K)`$ and $`c_s > 0`$, so $`(K, K)`$ is not a Nash equilibrium in a simultaneous one-shot game. Preemptive Dark Forest dominance therefore requires either **asynchronous detection** (striking first before the target detects you) or **positive preemption advantage** ($`p_k > Q_1(K, K)`$, as in continuous-time Fudenberg–Tirole preemption races).

**Proposition 2.1 (Classification of the Cosmic Stage Game).** *Suppose preemption advantage holds strictly: $`p_k - Q_1(K, K) > 0`$. In the Axiom 1 limit ($`L \to \infty`$):*
1. *(Dark Forest Strict Dominance): If $`\phi > Q_1(K, P)`$, then Strike ($`K`$) strictly dominates Peace ($`P`$) and $`(K, K)`$ is the unique Nash equilibrium ($`p^* = 0`$).*
2. *(Cosmic Stag Hunt): If $`\phi < Q_1(K, P)`$, both $`(P, P)`$ and $`(K, K)`$ are pure Nash equilibria, with $`(P, P)`$ Pareto-superior. The mixed-strategy belief threshold $`p^* = \mathbb{P}(\text{rival plays } K)`$ above which $`K`$ is the unique best response converges to:*

   $`\displaystyle \lim_{L \to \infty} p^* = \frac{Q_1(K, P) - \phi}{\big(Q_1(K, P) - \phi\big) + \big(p_k - Q_1(K, K)\big)}.`$

   *Hence $`(K, K)`$ is strictly Harsanyi–Selten **risk-dominant** ($`p^* < 1/2`$) iff $`Q_1(K, P) - \phi < p_k - Q_1(K, K)`$, and as $`Q_1(K, P) \downarrow \phi`$ from above (holding $`p_k - Q_1(K, K) > 0`$ fixed), $`p^* \to 0^+`$.*

### 2.2 Theorem 2.1: Unified Relativistic Electronic Mail Game (Morris–Rob–Shin Risk-Dominance Collapse)

Can benevolent civilizations coordinate on the Pareto-superior $`(P, P)`$ equilibrium of the Cosmic Stag Hunt via interstellar messages? We embed Rubinstein's (1989) Electronic Mail Game directly into relativistic spacetime using the **exact Section 2.1 $`O(L)`$ mortality payoffs**.

Nature draws $`\omega \in \{\omega_{\text{safe}}, \omega_{\text{hostile}}\}`$ with prior $`\mathbb{P}(\omega_{\text{hostile}}) = \mu_0 \in (0, 1)`$. In $`\omega_{\text{hostile}}`$, Strike ($`K`$) strictly dominates $`P`$ and civilization $`B`$'s strike margin $`U_B(K, K \mid \omega_{\text{hostile}}) - U_B(P, K \mid \omega_{\text{hostile}})`$ is parameterized to equal $`\Delta_{\text{risk}}`$ (with Condition 1 remaining sufficient whenever the hostile-state strike margin is at least $`\Delta_{\text{risk}}`$). In $`\omega_{\text{safe}}`$, payoffs follow Section 2.1's Cosmic Stag Hunt ($`\Delta_{\text{peace}} \equiv U(P,P) - U(K,P) = (Q_{KP} - \phi)L + g + c_s > 0`$ and $`\Delta_{\text{risk}} \equiv U(K,K) - U(P,K) = (p_k - Q_{KK})L - c_s > 0`$). Civilization $`A`$ observes $`\omega`$; if $`\omega = \omega_{\text{safe}}`$, $`A`$ sends a peace signal across distance $`d > 0`$, triggering automated confirmations with one-way light delay $`\tau = d/c`$ and per-transit failure/decoherence probability $`\varepsilon(d) = 1 - e^{-\lambda_{\text{noise}} d/c} \in (0, 1)`$. Let $`T_A, T_B \in \mathbb{Z}_{\ge 0}`$ be message counts sent before silence falls.

**Theorem 2.1 (Relativistic Email Game Uniqueness & Risk-Dominance Collapse).** *Always playing $`K`$ is trivially a Bayesian Nash Equilibrium (BNE) for all parameters. Restricting to equilibria in which $`A`$ plays its dominant action $`K`$ at $`T_A = 0`$ ($`\omega = \omega_{\text{hostile}}`$), **every** BNE uniquely forces Strike ($`K`$) across all finite confirmation counts $`m \in \mathbb{N}`$ by iterated dominance if and only if two conditions hold:*
1. *(Base Uniqueness at $`T_B = 0`$): With posterior $`p_B(0) = \frac{\mu_0}{\mu_0 + (1 - \mu_0)\varepsilon(d)}`$,*

   $`\displaystyle \frac{\Delta_{\text{peace}}}{\Delta_{\text{risk}}} < \frac{p_B(0)}{1 - p_B(0)} = \frac{\mu_0}{(1 - \mu_0)\varepsilon(d)}.`$

2. *(Inductive Collapse for all $`m \ge 1`$): Conditional on $`T_A = m`$, $`A`$'s exact Bayesian posterior that $`T_B = m - 1`$ is $`z = \frac{1}{2 - \varepsilon(d)} > \frac{1}{2}`$ (independent of $`m`$), forcing $`K`$ iff:*

   $`\displaystyle \frac{\Delta_{\text{peace}}}{\Delta_{\text{risk}}} < \frac{z}{1 - z} = \frac{1}{1 - \varepsilon(d)}.`$

3. *(Exact Axiom 1 Limit, $`L \to \infty`$): Taking $`L \to \infty`$, inductive collapse holds iff the **Risk-Dominance Ratio** satisfies:*

   $`\displaystyle \mathcal{R}_{\text{RD}} \;\equiv\; \frac{Q_1(K, P) - \phi}{p_k - Q_1(K, K)} \;<\; \frac{1}{1 - \varepsilon(d)}.`$

   *Consequently, under stealth offense dominance ($`(K, K)`$ risk-dominant, $`\mathcal{R}_{\text{RD}} < 1`$), finite-speed communication **cannot** rescue cooperation even after $`m = 10^{100}`$ confirmations. Conversely, under strong mutual deterrence ($`(P, P)`$ strongly risk-dominant, $`\mathcal{R}_{\text{RD}} > \frac{1}{1-\varepsilon}`$), **Email Game collapse fails even under strict Axiom 1 ($`L \to \infty`$)**.*

*Proof.* At $`T_B = 0`$, even under the most optimistic belief that $`A`$ plays $`P`$ for all $`T_A \ge 1`$, $`B`$'s expected margin for $`K`$ over $`P`$ is $`p_B(0)\Delta_{\text{risk}} - (1 - p_B(0))\Delta_{\text{peace}} > 0`$, yielding Condition 1. For $`m \ge 1`$, assuming by induction that both players play $`K`$ for all counts $`< m`$, conditional on $`T_A = m`$ the only two consistent histories are $`(m, m-1)`$ with probability $`(1-\varepsilon)^{2m-2}\varepsilon`$ and $`(m, m)`$ with probability $`(1-\varepsilon)^{2m-1}\varepsilon`$. By Bayes' rule, $`z = \frac{\varepsilon}{\varepsilon + (1-\varepsilon)\varepsilon} = \frac{1}{2-\varepsilon}`$, yielding margin $`z \Delta_{\text{risk}} - (1-z)\Delta_{\text{peace}} > 0 \iff \Delta_{\text{peace}}/\Delta_{\text{risk}} < \frac{1}{1-\varepsilon}`$. Taking $`L \to \infty`$ divides numerator and denominator by $`L`$, yielding $`\mathcal{R}_{\text{RD}} < \frac{1}{1-\varepsilon}`$. Symmetric conditioning at $`T_B = m`$ completes induction over all $`m \ge 1`$. $`\blacksquare`$

| Strategic Calibration ($`d = 100\text{ ly}, \lambda_{\text{noise}} = 10^{-4}, \varepsilon = 0.00995, L = 10^5`$) | Base Posterior $`p_B(0)`$ | Inductive $`z`$ | Risk-Dom. Ratio $`\mathcal{R}_{\text{RD}}`$ | Base Forces $`K`$? | Inductive Forces $`K`$? | Unique Collapse to $`K`$? |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| Stealth Offense ($`\pi_{\text{ret}} = 0.05, \mu_0 = 10^{-2}`$) | 0.5038 | 0.502500 | **0.0710** | Yes | Yes | **Yes (All $`m`$)** |
| Stealth Offense, Ultra-Low Prior ($`\pi_{\text{ret}} = 0.05, \mu_0 = 10^{-4}`$) | 0.0100 | 0.502500 | **0.0710** | *No (Noise Excuses)* | Yes | *No (Coop. BNE Exists)* |
| Weak Deterrence ($`\pi_{\text{ret}} = 0.20, \mu_0 = 10^{-2}`$) | 0.5038 | 0.502500 | **0.5224** | Yes | Yes | **Yes (All $`m`$)** |
| Strong Cosmic MAD ($`\pi_{\text{ret}} = 0.60, \mu_0 = 10^{-1}`$) | 0.9178 | 0.502500 | **3.5928** | Yes | *No* | **No (MAD Escapes Collapse!)** |

*Table 2.1: Exact numerical verification of Theorem 2.1 ($`g = 1.0, c_s = 0.2, p_k = 0.98, p_{\text{sim}} = 0.55, q_{\text{exp}} = 0.02, r_0 = 0.50, \phi = 0.05`$). In Row 4, Condition 1 holds ($`p_B(0)/(1 - p_B(0)) = 11.17 > 3.5928`$), so $`B`$ would strike at $`T_B = 0`$, yet strong Cosmic MAD breaks Condition 2 ($`\mathcal{R}_{\text{RD}} = 3.5928 > 1.010`$) and prevents Email Game collapse across all $`m \ge 1`$ even at $`L = 10^5`$ and $`\mu_0 = 10\%`$!*

### 2.3 Theorem 2.2: Technological Singularities, Exact Skellam/Bessel Monotonicity & Relativistic Transit Lag

Even with complete information of present benevolence ($`\mu_0 = 0`$), stochastic technological breakthroughs create a **Fearon–Powell Dynamic Commitment Problem**: a weaker civilization cannot credibly commit its post-singularity future self not to exploit future dominance under Axiom 2.

Model technological breakthroughs as independent homogeneous Poisson jump processes $`N_A(t) \sim \text{Poisson}(\lambda_A t)`$ and $`N_B(t) \sim \text{Poisson}(\lambda_B t)`$ (the unit-jump case of a compound Poisson process), where civilization $`A`$ currently holds a technological lead requiring $`\Delta K \in \mathbb{Z}_{\ge 1}`$ net jumps by $`B`$ ($`N_B - N_A \ge \Delta K`$) to neutralize $`A`$'s first-strike superiority. Define the Skellam upper-tail neutralization probability over blind window $`\Delta t`$:

```math
\psi(\Delta t; \Delta K) = \mathbb{P}\!\big(N_B(\Delta t) - N_A(\Delta t) \ge \Delta K\big).
```

**Relativistic Blind-Window Accounting:** Because $`A`$'s telescope telemetry at $`t = 0`$ is already stale by $`d/c`$ and a relativistic strike launched at $`t = 0`$ takes $`d/v_s \ge d/c`$ to arrive, an **immediate strike** already faces an irreducible transit blind window $`\tau_{\text{now}} = d/c + d/v_s`$, yielding interception/counterattack mortality $`\eta_0 + \psi(\tau_{\text{now}}; \Delta K)\,p_{\text{def}}`$. Waiting one causal round-trip verification cycle ($`2d/c`$) expands the unobserved blind window to $`\tau_{\text{wait}} = \tau_{\text{now}} + 2d/c = 3d/c + d/v_s`$.

**Theorem 2.2 (Preventive Annihilation Under Symmetric Singularities & Transit Lag).** *Under symmetric innovation rates $`\lambda_A = \lambda_B = \lambda > 0`$ (defining Relativistic Epistemic Drift $`\kappa \equiv \lambda d/c`$):*
1. *(Exact Skellam/Bessel Monotonicity): For every $`\Delta K \ge 1`$, $`\psi(\Delta t; \Delta K)`$ is strictly increasing in $`\mu = \lambda \Delta t > 0`$ and converges to $`1/2`$ as $`\mu \to \infty`$, with exact derivative:*

   $`\displaystyle \frac{d\psi}{d\mu} = e^{-2\mu}\Big[I_{\Delta K - 1}(2\mu) - I_{\Delta K}(2\mu)\Big] > 0,`$

   *where $`I_k`$ is the modified Bessel function of the first kind.*
2. *(Relativistic Preventive-Strike Condition): Immediate preventive annihilation strictly dominates waiting one round-trip $`2d/c`$ iff:*

   $`\displaystyle \psi(\tau_{\text{wait}}; \Delta K)\,p_k' \;>\; \eta_0 + \psi(\tau_{\text{now}}; \Delta K)\,p_{\text{def}} + \frac{g + c_s}{L}.`$

3. *(Asymmetric Innovation Caveat): If the technologically superior civilization also innovates strictly faster ($`\lambda_A > \lambda_B`$), then $`\lim_{\Delta t \to \infty} \psi(\Delta t; \Delta K) = 0`$ by the Strong Law of Large Numbers, eliminating the preventive-war imperative at large separations.*

*Proof.* For $`\lambda_A = \lambda_B = \lambda`$ and $`\mu = \lambda \Delta t`$, the Skellam PMF is $`p_k(\mu) = \mathbb{P}(N_B - N_A = k) = e^{-2\mu} I_{|k|}(2\mu)`$. Using $`I_k'(z) = \frac{1}{2}(I_{k-1}(z) + I_{k+1}(z))`$, differentiating term-by-term gives $`\frac{dp_k}{d\mu} = e^{-2\mu}[(I_{k-1} - I_k) - (I_k - I_{k+1})]`$. Summing $`k = \Delta K`$ to $`\infty`$ telescopes exactly to $`\frac{d\psi}{d\mu} = e^{-2\mu}[I_{\Delta K - 1}(2\mu) - I_{\Delta K}(2\mu)]`$. To prove strict positivity for all $`\Delta K \ge 1, \mu > 0`$: first, $`I_0(2\mu) - I_1(2\mu) = \frac{1}{\pi}\int_0^\pi e^{2\mu\cos\theta}(1 - \cos\theta)\,d\theta > 0`$, so $`p_1/p_0 < 1`$. Second, every Poisson PMF is discrete log-concave, and log-concavity is preserved under independent convolution, so $`p_k^2 \ge p_{k-1} p_{k+1}`$ for all $`k \in \mathbb{Z}`$. Hence $`p_k/p_{k-1} \le p_{k-1}/p_{k-2} \le \dots \le p_1/p_0 < 1`$, proving $`I_{\Delta K - 1}(2\mu) > I_{\Delta K}(2\mu)`$ strictly for every $`\Delta K \ge 1`$. Symmetry around $`0`$ plus $`\mathbb{P}(|D| < \Delta K) = O(\mu^{-1/2}) \to 0`$ yields $`\lim_{\mu \to \infty} \psi = 1/2`$. Comparing expected utility of waiting ($`g - \psi(\tau_{\text{wait}}) p_k' L`$) against immediate strike ($`-c_s - [\eta_0 + \psi(\tau_{\text{now}}) p_{\text{def}}] L`$) yields Part 2; Part 3 follows because $`\frac{N_B(\Delta t) - N_A(\Delta t)}{\Delta t} \xrightarrow{\text{a.s.}} \lambda_B - \lambda_A < 0`$. $`\blacksquare`$

---

## Chapter 3: The Relativistic Repeated Game & Scale-Invariant Cooperation Horizon

### 3.1 Theorem 3.1: Backward Unraveling Under a Deterministic Horizon

If $`t^*`$ from Lemma 1.2 is common knowledge and deterministic, creating a known final round $`T = \lfloor t^*/(2d/c) \rfloor`$ whose unique stage Nash equilibrium is zero-sum conflict $`(K, K)`$, standard finite-horizon backward induction unravels cooperation back to $`t = 0`$.

### 3.2 Theorem 3.2: Relativistic Cooperation Horizon (Finite Stakes vs. Strict Axiom 1)

Suppose instead that the resource-collision and astrophysical termination epoch is stochastic with memoryless hazard rate $`\lambda_{\text{eff}} = r + \lambda_{\text{coll}} > 0`$. If civilization $`A`$ defects at $`t = 0`$, $`B`$ cannot observe defection until $`t = d/c`$ and $`B`$'s Grim-Trigger punishment cannot arrive until $`\tau_2 = 2d/c`$. During $`[0, \tau_2]`$, $`A`$ locks in irreversible immunity from punishment with probability $`p_{\text{lock}}(d) = 1 - (1 - p_0)\,e^{-\lambda_{\text{tech}} \tau_2}`$.

**Theorem 3.2a (Finite-Punishment Repeated Game).** *When peaceful flow is $`\gamma_c`$, unilateral defection flow is $`\gamma_d > \gamma_c`$, and off-path punishment severity is finite $`L_{\text{pun}} > 0`$, on-path no-deviation ($`V_C \ge V_{\text{dev}}(d)`$) holds iff:*

```math
d \;\le\; d_{\text{coop}}^{*,\text{fin}} \;\equiv\; \max\!\left\{0,\;\; \frac{c}{2(\lambda_{\text{eff}} + \lambda_{\text{tech}})} \ln\!\left(\frac{(1 - p_0)\big(\gamma_d + \lambda_{\text{eff}} L_{\text{pun}}\big)}{\gamma_d - \gamma_c}\right)\right\}.
```

*Crucial Scaling Property:* Holding finite flow temptation $`\gamma_d - \gamma_c`$ fixed while sending $`L_{\text{pun}} \propto L \to \infty`$ (with $`p_0 < 1`$) sends $`d_{\text{coop}}^{*,\text{fin}} \to +\infty`$, because an $`O(1)`$ welfare gain can never outweigh an $`O(L)`$ extinction risk at any finite distance!

To obtain a **nontrivial finite cooperation horizon under strict Axiom 1 ($`L \to \infty`$)**, defection itself must be driven by **survival hazard reduction**: suppose peaceful coexistence carries ambient tension mortality rate $`\phi_c L`$ (present value $`V_C = -\frac{\phi_c}{\lambda_{\text{eff}}} L`$), whereas unilateral defection lowers own ongoing hazard rate to $`\phi_d L < \phi_c L`$ during $`[0, \tau_2]`$ and post-lock-in, at the risk of retaliatory extinction penalty $`-p_{\text{ret}} L`$ at $`t = \tau_2`$ if lock-in fails.

**Theorem 3.2b (Strict Axiom 1 Scale-Invariant Cooperation Horizon, $`L \to \infty`$).** *In the survival-scaled relativistic repeated game with $`\phi_c > \phi_d \ge 0`$ and $`\lambda_{\text{eff}} p_{\text{ret}} > \phi_d`$, the extinction penalty $`L`$ cancels identically. Perpetual Grim-Trigger cooperation is a **Subgame Perfect Equilibrium (SPE)** if and only if:*
1. *(On-Path Relativistic Horizon): Separation $`d`$ satisfies:*

   $`\displaystyle d \;\le\; d_{\text{coop}}^{*,\text{A1}} \;\equiv\; \max\!\left\{0,\;\; \frac{c}{2(\lambda_{\text{eff}} + \lambda_{\text{tech}})} \ln\!\left(\frac{(1 - p_0)\big(\lambda_{\text{eff}} p_{\text{ret}} - \phi_d\big)}{\phi_c - \phi_d}\right)\right\}.`$

2. *(Off-Path Credibility / Subgame Perfection): Executing the punishment $`-p_{\text{ret}} L`$ in the off-path subgame after observing defection is sequentially rational—which requires either (i) mutual-war reversion $`(K, K)`$ being a stage-game Nash equilibrium ($`p_k > Q_1(K, K)`$), or (ii) pre-committed automated second-strike execution (Chapter 4.1).*

*Proof.* Perpetual cooperation yields $`V_C/L = -\phi_c/\lambda_{\text{eff}}`$. One-shot defection at $`t = 0`$ yields:

```math
\frac{V_{\text{dev}}(d)}{L} = -\frac{\phi_d}{\lambda_{\text{eff}}}\!\left(1 - e^{-\lambda_{\text{eff}} \tau_2}\right) + e^{-\lambda_{\text{eff}} \tau_2}\!\left[\left(1 - (1-p_0)e^{-\lambda_{\text{tech}} \tau_2}\right)\!\left(-\frac{\phi_d}{\lambda_{\text{eff}}}\right) - (1-p_0)e^{-\lambda_{\text{tech}} \tau_2} p_{\text{ret}}\right].
```

The $`\pm\frac{\phi_d}{\lambda_{\text{eff}}} e^{-\lambda_{\text{eff}}\tau_2}`$ terms cancel identically, giving:

```math
\frac{V_{\text{dev}}(d)}{L} = -\frac{\phi_d}{\lambda_{\text{eff}}} - (1 - p_0)\,e^{-(\lambda_{\text{eff}} + \lambda_{\text{tech}})\tau_2}\!\left(p_{\text{ret}} - \frac{\phi_d}{\lambda_{\text{eff}}}\right),
```

which is strictly increasing in $`d`$. Setting $`V_C/L \ge V_{\text{dev}}(d)/L`$ and solving for $`d = c\tau_2/2`$ yields $`d_{\text{coop}}^{*,\text{A1}}`$ (independent of $`L`$, hence exact as $`L \to \infty`$; and note that $`d_{\text{coop}}^{*,\text{A1}} = 0`$ whenever $`p_0 \ge 1 - \frac{\phi_c - \phi_d}{\lambda_{\text{eff}} p_{\text{ret}} - \phi_d}`$). Combined with Condition 2 ensuring sequential rationality off the equilibrium path, Grim Trigger constitutes an SPE. $`\blacksquare`$

| Singularity Rate $`\lambda_{\text{tech}}`$ ($`\text{yr}^{-1}`$) | $`p_0 = 0.00`$ | $`p_0 = 0.30`$ | $`p_0 = 0.60`$ | $`p_0 = 0.72`$ |
| :---: | :---: | :---: | :---: | :---: |
| $`10^{-4}`$ (Slow Tech Evolution) | **344.50 ly** | 259.58 ly | 126.34 ly | 41.42 ly |
| $`10^{-3}`$ (Millennial Leaps) | **241.15 ly** | 181.71 ly | 88.44 ly | 28.99 ly |
| $`10^{-2}`$ (Centennial Singularities) | **60.29 ly** | 45.43 ly | 22.11 ly | 7.25 ly |
| $`5 \times 10^{-2}`$ (Rapid Explosion) | **13.91 ly** | 10.48 ly | 5.10 ly | 1.67 ly |

*Table 3.1: Strict Axiom 1 scale-invariant Critical Cooperation Radius $`d_{\text{coop}}^{*,\text{A1}}`$ ($`\phi_c = 4\times 10^{-4}\text{ yr}^{-1}, \phi_d = 0, \lambda_{\text{eff}} = 2\times 10^{-3}\text{ yr}^{-1}, p_{\text{ret}} = 0.85`$, exact as $`L \to \infty`$). Maximum numerical residual $`|V_C/L - V_{\text{dev}}(d_{\text{coop}}^{*,\text{A1}})/L|`$ across all 16 table entries is **`8.33 × 10⁻¹⁷`** (verified directly in [test_models.py](src/test_models.py)).*

![Figure 1: Relativistic Epistemic Drift and Axiom-1 Cooperation Horizon](figures/fig1_foundations.png)

*Figure 1: **(A)** Exact symmetric Skellam probability $`\psi(2\kappa; \Delta K)`$ alongside relativistic strike-transit wait curve $`\psi(\tau_{\text{wait}}; 1)`$ ($`v_s = 0.85c`$, dashed) versus Relativistic Epistemic Drift $`\kappa = \lambda d/c`$ (Theorem 2.2). **(B)** Strict Axiom 1 scale-invariant Cooperation Horizon $`d_{\text{coop}}^{*,\text{A1}}`$ (Theorem 3.2b, $`L \to \infty`$) partitioning the Federated Cooperation Zone ($`d \le d_{\text{coop}}^{*,\text{A1}}`$) from the Dark Forest Exterior ($`d > d_{\text{coop}}^{*,\text{A1}}`$).*

---

## Chapter 4: Strategic Deterrence, Brinkmanship, and Cosmic MAD

### 4.1 The Credibility Paradox of Cosmic Deterrence

Beyond $`d_{\text{coop}}^{*,\text{A1}}`$, reciprocal treaties fail. Can a weaker civilization deter a predator via **Cosmic Mutually Assured Destruction (MAD)**—an automated coordinate-broadcast dead-man's switch or hidden relativistic second-strike arsenal? Under strict Axiom 1, a **discretionary** rational defender cannot credibly pull a mutual-extinction trigger after an attack if restraint leaves any residual survival probability $`\epsilon_{\text{surv}} > 0`$. Resolving this subgame-imperfection requires **Schelling Commitment Technology**: tamper-proof automated execution (reliability $`\pi_{\text{ret}}`$) or delegation to a "Swordholder" whose private commitment type $`\theta_B \in \{\mathcal{C}, \mathcal{W}\}`$ carries perceived prior $`\mu_C = \mathbb{P}(\theta_B = \mathcal{C})`$.

### 4.2 Theorem 4.1: Cosmic MAD Stability Threshold & Swordholder Cliff

**Theorem 4.1 (2-Player Stage-Game MAD Stability Threshold).** *In the Section 2.1 stage game, Attacker $`A`$ facing future threat $`\phi`$ from Defender $`B`$ is deterred from preemptive strike ($`U_A(K, P) \le U_A(P, P)`$) iff:*

```math
\pi_{\text{ret}} \;\ge\; \pi_{\text{ret}}^* \;\equiv\; \max\!\left\{0,\;\; 1 - \frac{1 - \phi + (g + c_s)/L}{(1 - q_{\text{exp}})\big(1 - (1 - p_k) r_0\big)}\right\},
```

*which reduces in the stealth, offense-dominant Axiom 1 limit ($`q_{\text{exp}} \to 0, p_k \to 1, L \to \infty`$) to the **Linear Parity Law** $`\pi_{\text{ret}}^* = \phi`$.*

**Corollary 4.1.1 (The Swordholder Cliff).** *When Committed type $`\mathcal{C}`$ retaliates with probability $`\pi_{\mathcal{C}}`$ and Weak type $`\mathcal{W}`$ with $`\pi_{\mathcal{W}} < \pi_{\text{ret}}^* < \pi_{\mathcal{C}}`$, deterrence holds iff perceived resolve satisfies $`\mu_C \ge \mu_C^* \equiv \frac{\pi_{\text{ret}}^* - \pi_{\mathcal{W}}}{\pi_{\mathcal{C}} - \pi_{\mathcal{W}}}`$. Under explicit benchmark calibration ($`\phi = 0.35, q_{\text{exp}} = 0.02, p_k = 0.96, r_0 = 0.35, g = 2.0, c_s = 0.5, L = 1{,}000, \pi_{\mathcal{C}} = 0.95, \pi_{\mathcal{W}} = 0.05`$), exact deterrence requires $`\pi_{\text{ret}}^* = 0.3247`$ and $`\mu_C^* = 0.3053`$. Furthermore, if the attacker researches counter-deterrence breakthroughs at Poisson rate $`\lambda_{\text{counter}}`$, MAD is metastable with expected lifetime $`T_{\text{MAD}} = 1/\lambda_{\text{counter}}`$.*

---

## Chapter 5: Signaling Games, The Great Silence, and the Grabby Mask-Off Threshold

### 5.1 Theorem 5.1: Super-Exponential Light-Cone Exposure & Homeworld Silence

Suppose civilizations occupy a spatial Poisson field of density $`\rho_{\text{civ}}`$ per $`\text{ly}^3`$ (or thin-disk density $`\rho_{\text{disk}}`$ per $`\text{ly}^2`$), of which fraction $`x_D \in (0, 1]`$ are Dark Forest Hunters. Let $`t`$ denote **elapsed time since initial high-power beacon emission** (assuming a directed/high-power beacon detectable with probability $`\nu_{\text{loc}}`$ within range $`ct \le R_{\max}`$; for weak isotropic leakage, inverse-square $`1/r^2`$ attenuation truncates effective detection at $`R_{\max}`$).

**Theorem 5.1 (Weibull Broadcast Mortality Law & Homeworld Silence Dominance).** *The probability that a homeworld broadcaster avoids lethal Hunter interception up to elapsed time $`t`$ since first emission obeys a super-exponential Weibull ($`k = 3`$ or $`k = 2`$) survival law:*

```math
S_{\text{3D}}(t) = \exp\!\left(-\frac{4}{3}\pi \rho_{\text{civ}} x_D \nu_{\text{loc}} p_k (ct)^3\right), \qquad S_{\text{2D}}(t) = \exp\!\left(-\pi \rho_{\text{disk}} x_D \nu_{\text{loc}} p_k (ct)^2\right).
```

*Strategic Implication:*
1. *(Direct Homeworld Silence by Strict Dominance): Because passive listening has zero homeworld coordinate leakage ($`\nu_{\text{listen}} = 0`$) whereas active homeworld transmission incurs $`1 - S(t) \to 1`$ for any $`x_D > 0`$, **Homeworld Silence strictly dominates Homeworld Broadcasting** under Axiom 1 ($`L \gg g`$) for every non-hegemonic civilization—without requiring any off-path signaling refinement.*
2. *(Decoy Honey-Pot Babbling Equilibrium): If civilizations can deploy expendable remote decoy relays decoupled from their homeworld ($`\nu_{\text{decoy}}^{\text{home}} = 0`$), predatory Hunters can cheaply mimic benevolent beacons from decoys to lure naive replies; hence even observed "friendly beacons" form a **babbling/trap equilibrium** that fails to establish credibility and reinforces receiver homeworld silence.*

| Elapsed Time $`t`$ (yr) | Geometry (Matched Mean Spacing $`126.0\text{ ly}`$) | $`x_D = 0.1\%`$ | $`x_D = 1.0\%`$ | $`x_D = 5.0\%`$ | $`x_D = 20.0\%`$ |
| :---: | :--- | :---: | :---: | :---: | :---: |
| $`t = 97`$ yr | 3D ($`\rho_{\text{3D}} = 5.0\times 10^{-7}\text{ ly}^{-3}`$) / 2D ($`\rho_{\text{2D}} = 6.30\times 10^{-5}\text{ ly}^{-2}`$) | 99.85% / 99.85% | 98.47% / 98.51% | 92.58% / 92.76% | 73.46% / 74.04% |
| $`t = 303`$ yr | 3D / 2D | 95.40% / 98.54% | 62.46% / 86.35% | 9.51% / 48.01% | 0.01% / 5.31% |
| $`t = 600`$ yr | 3D / 2D | **69.40%** / 94.41% | **2.59%** / 56.25% | **0.00%** / 5.63% | **0.00%** / 0.00% |

*Table 5.1: Exact Weibull survival probabilities $`S_{\text{3D}}(t)`$ and $`S_{\text{2D}}(t)`$ at **matched $`126.0\text{ ly}`$ mean neighbor spacing** ($`\nu_{\text{loc}} = 0.85, p_k = 0.95`$). For $`t < 100`$ yr, 2D and 3D survival nearly coincide; by $`t = 600`$ yr, volumetric $`t^3`$ scaling crushes 3D survival to `2.59%` even at $`x_D = 1\%`$.*

### 5.2 Theorem 5.2: Consistent Clamped Grabby Singleton "Mask-Off" Threshold

Why would any civilization abandon stealth and expand visibly (Hanson et al., 2021 "Grabby Aliens")? Consider mutually consistent population fractions $`x_G \ge 0`$ (Grabby expanders moving at velocity $`v_{\text{exp}} \le c`$) and $`x_D \ge 0`$ (Hunters) satisfying $`x_G + x_D \le 1`$. Over horizon $`T`$, a hiding civilization faces probability $`p_{\text{engulf}} = 1 - \exp\!\big(-\rho_{\text{civ}} x_G V(v_{\text{exp}} T)\big)`$ of physical engulfment by a Grabby neighbor. As a tractable first-order benchmark isolating Hunter interception against hiding engulfment, we assume negligible Grabby-on-Grabby lethal mortality during open expansion and approximate expected uncontested volume capture via the single-radius overlap factor $`\mathbb{E}[V_{\text{cap}}] = V(v_{\text{exp}} T)\exp\!\big(-\rho_{\text{civ}} x_G V(v_{\text{exp}} T)\big)`$ (valued at $`v_{\text{res}}`$ per unit volume) rather than the stricter two-bubble collision volume $`V(2v_{\text{exp}} T) = 8 V(v_{\text{exp}} T)`$; incorporating rival-bubble combat or two-bubble collision crowding would further tighten the risk budget at high $`v_{\text{exp}}`$. Meanwhile, open expansion exposes the civilization to $`N_{\text{hunters}}^{\text{cone}} = \rho_{\text{civ}} x_D \nu_{\text{loc}} V(c T)`$ potential Hunters.

**Theorem 5.2 (Clamped Grabby Mask-Off Threshold).** *Let the effective risk budget be $`B \equiv p_{\text{engulf}} + \frac{v_{\text{res}}\,\mathbb{E}[V_{\text{cap}}]}{L}`$. Open relativistic expansion weakly dominates stealth hiding iff incoming enemy strike lethality against civilization $`i`$ satisfies $`p_k^{\text{against } i} \le p_k^{\max}`$, where:*

```math
p_k^{\max} = \begin{cases} 1 & \text{if } B \ge 1 \text{ or } N_{\text{hunters}}^{\text{cone}} = 0, \\[4pt] \min\!\left\{1,\;\; \dfrac{-\ln(1 - B)}{N_{\text{hunters}}^{\text{cone}}}\right\} & \text{if } B < 1 \text{ and } N_{\text{hunters}}^{\text{cone}} > 0. \end{cases}
```

| Grabby Velocity $`v_{\text{exp}}`$ ($`\rho_{\text{civ}}=5\times 10^{-7}, x_G=0.20, x_D=0.10, T=400\text{ yr}, \nu_{\text{loc}}=0.85, v_{\text{res}}=10^{-4}, L=10^5`$) | Hiding Engulfment $`p_{\text{engulf}}`$ | Risk Budget $`B`$ | Ceiling $`p_k^{\max}`$ | Required Defense Dominance ($`1 - p_k^{\max}`$) |
| :---: | :---: | :---: | :---: | :---: |
| $`0.10c`$ | 2.65% | 0.0267 | 0.0024 | **99.76%** |
| $`0.25c`$ | 34.22% | 0.3450 | 0.0371 | **96.29%** |
| $`0.40c`$ | 82.02% | 0.8233 | 0.1521 | **84.79%** |
| $`0.60c`$ | 99.69% | 0.9971 | 0.5135 | **48.65%** |

*Table 5.2: Consistent clamped Grabby Mask-Off calibration ($`x_G + x_D = 0.30 \le 1`$, consistent $`\nu_{\text{loc}} = 0.85`$, $`N_{\text{hunters}}^{\text{cone}} = 11.39`$).*

![Figure 2: Cosmic MAD Deterrence Threshold and The Great Silence Law](figures/fig2_deterrence_silence.png)

*Figure 2: **(A)** Theorem 4.1 deterrence threshold $`\pi_{\text{ret}}^*`$ with exact Swordholder Cliff ($`\pi_{\text{ret}}^* = 0.3247, \mu_C^* = 0.3053`$). **(B)** Matched $`126\text{ ly}`$ 3D (solid) vs. 2D (dashed) survival probability $`S(t)`$ vs. elapsed time since first emission (Theorem 5.1).*

---

## Chapter 6: Evolutionary Game Theory & State-Dependent Replicator Ecology

We analyze the 4-strategy nonlinear $`N`$-player replicator-mutator ecology on $`\Delta^3 = \{\mathbf{x} = (x_C, x_H, x_D, x_S)\}`$:
- **$`C`$ (Cooperator / Broadcaster):** visibility $`\nu_C = 0.90`$, optional broadcast upkeep $`c_C \ge 0`$ ($`c_C = 0`$ in Chapter 6 baseline; $`c_C = 0.4`$ in Chapter 8 bistability).
- **$`H`$ (Hider):** passive stealth $`\nu_H = 0.12`$, never fires.
- **$`D`$ (Dark Forest Hunter):** passive stealth $`\nu_D = 0.12`$, endogenous $`N`$-player strike-flash exposure:

  $`\displaystyle q_{\text{exp}}^{\text{eff}}(x_D) = q_0 + (1 - q_0)\Big(1 - \exp\!\big(-N_{\text{obs}} \xi_{\text{flash}} p_k x_D\big)\Big).`$

- **$`S`$ (Sentinel):** visibility $`\nu_S = 0.60`$, deterrence upkeep $`c_d`$, dead-man's switch $`\pi_{\text{ret}}`$.

### 6.1 Exact EGT Deterrence Threshold & Bounded-Rationality QRE Sensitivity

Solving the Hunter's exact indifference condition against $`S`$ directly from the EGT payoff matrix—$`A_{DS}^{\text{strike}}(x_D) = A_{DS}^{\text{det}} = -\phi L`$ (noting a deterred Hunter earns zero trade surplus $`g`$!)—yields the **exact state-dependent EGT deterrence threshold**:

```math
\pi_{\text{ret}}^{*,\text{EGT}}(x_D) = \max\!\left\{0,\;\; 1 - \frac{(1 - p_k \phi) L + c_s}{p_k b_{\text{res}} + \big(1 - q_{\text{exp}}^{\text{eff}}(x_D)\big)\big(1 - (1-p_k) r_0\big) L}\right\},
```

which evaluates to **$`\pi_{\text{ret}}^{*,\text{EGT}}(0) = 0.1680`$** for *both* Panel A ($`g = 3.0`$) and Panel B ($`g = 5.0`$)—completely independent of $`g`$!

Under `hunter_mode = "strategic"`, upon detecting any target $`j \in \{C, H, D, S\}`$, a Hunter compares the exact conditional payoff of striking ($`u_{\text{strike}, j}(x_D)`$) against refraining ($`u_{\text{ref}} = -\phi L`$) and fires according to the **McKelvey–Palfrey Quantal Response Equilibrium (QRE) bounded-rationality logit rule**:

```math
p_{\text{strike}, j}(x_D) = \sigma\!\left(\frac{u_{\text{strike}, j}(x_D) - (-\phi L)}{\tau_{\text{br}}}\right).
```

Our baseline phase atlas uses **$`\tau_{\text{br}} = 0.25`$ ($`0.25\%`$ of $`L`$)**, verified RK4 step-size invariant across `dt = 0.12` vs. `0.04` (`test_14`). By contrast, `hunter_mode = "blind"` models hard-wired automated Berserkers that fire unconditionally on every detection.

> [!IMPORTANT]
> **Critical Finding on Bounded Rationality ($`\tau_{\text{br}} > 0`$) vs. Exact Step-Function Rationality ($`\tau_{\text{br}} \to 0`$):** Away from strike indifference, $`\tau_{\text{br}} = 0.25`$ closely approximates exact best response. However, on the **high-flash sliding manifold ($`\xi_{\text{flash}} \ge 0.12`$)** where $`u_{\text{strike}, U}(x_D^*) \approx -\phi L`$, $`\tau_{\text{br}}`$ is a **substantive behavioral parameter**, not mere numerical smoothing! At $`\tau_{\text{br}} = 0.25`$, Hunters still fire with ~23% probability when $`u_{\text{strike}} - u_{\text{ref}} = -0.3`$, preserving enough residual lethality to suppress open Cooperators ($`C \approx 2\%`$) and sustain a **Hider-dominated Quiet Forest ($`H \approx 84\%`$)**. As decision precision sharpens toward the exact rational limit ($`\tau_{\text{br}} \to 0`$, Table 6.2), flash deterrence shuts off strikes so abruptly that **Open Cooperators ($`C`$) overtake Hiders ($`H`$)**—reaching **`63.17%` $`C`$ vs. `7.33%` $`H`$** at $`\tau_{\text{br}} = 0.01`$!

| QRE Decision Temperature $`\tau_{\text{br}}`$ ($`\xi = 0.25, \pi = 0.05, \phi = 0.18, c_d = 1.5, g = 3.0, \tau_{\max} = 4{,}000`$) | Mutation $`\mu`$ | Asymptotic Mean $`[x_C, x_H, x_D, x_S]`$ (%) | Late Amp. | Dominant Population |
| :---: | :---: | :---: | :---: | :--- |
| $`\tau_{\text{br}} = 0.50`$ (Noisy Bounded Rationality) | $`10^{-4}`$ | $`[0.01,\; \mathbf{86.72},\; 13.25,\; 0.02]`$ | 0.0000 | **Quiet Forest ($`H+D`$)** |
| $`\tau_{\text{br}} = 0.25`$ (**Baseline QRE, Fig. 3A**) | $`10^{-4}`$ | $`[1.96,\; \mathbf{83.90},\; 14.12,\; 0.02]`$ | 0.0301* | **Flash Quiet Mix ($`C+H+D`$)** |
| $`\tau_{\text{br}} = 0.25`$ (Zero-Mutation Baseline QRE) | $`0`$ | $`[0.00,\; \mathbf{86.80},\; 13.20,\; 0.00]`$ | 0.0000 | **Quiet Forest ($`H+D`$)** |
| $`\tau_{\text{br}} = 0.10`$ (High-Precision QRE) | $`10^{-4}`$ | $`[6.71,\; \mathbf{79.90},\; 13.37,\; 0.02]`$ | 0.0049 | **Flash Quiet Mix ($`C+H+D`$)** |
| $`\tau_{\text{br}} = 0.05`$ (Sharp QRE Transition) | $`10^{-4}`$ | $`[27.04,\; \mathbf{59.79},\; 13.15,\; 0.02]`$ | 0.1079 | **Transitional Mix ($`C+H+D`$)** |
| $`\tau_{\text{br}} = 0.01`$ (**Near-Exact Rational Limit**) | $`10^{-4}`$ | $`[\mathbf{63.17},\; 7.33,\; 13.06,\; 16.44]`$ | 0.0223 | **Cooperator-Dominated ($`C+H+D+S`$)** |

*Table 6.2: Direct numerical proof of sliding-manifold sensitivity to Hunter decision precision $`\tau_{\text{br}}`$ (verified in `test_15` of [test_models.py](src/test_models.py), step-scaled down to `dt = 0.004`). \*At $`\tau_{\text{br}} = 0.25, \mu = 10^{-4}`$, the trajectory settles onto a persistent small-amplitude sliding-manifold oscillation (`late_amp = 0.0301`, below the `0.06` large-cycle classifier cutoff); at $`\mu = 0`$, $`C`$ vanishes completely to `0.00%`.*

### 6.2 Theorem 6.1: Asymptotic Cosmic Attractors, Hopf Bifurcation & Heteroclinic Cycles

Asymptotic integration out to $`\tau = 2{,}200`$–$`2{,}500`$ (with adaptive continuation up to $`\tau = 10{,}200`$ on slow boundary cells to eliminate finite-time stripes), Maynard Smith 1st- and 2nd-order ESS checks, and a `0.5%` active-strategy reporting threshold reveals **five structurally distinct evolutionary attractors** (all evaluated at consistent $`\phi_{\text{base}} = 0.18`$):

**Theorem 6.1 (Asymptotic Evolutionary Phase Structure).** *Under consistent baseline calibration ($`\phi_{\text{base}} = 0.18, q_0 = 0.005, p_k = 0.96, r_0 = 0.35, b_{\text{res}} = 2.0, c_s = 0.5, L = 100`$):*
1. *(Pure Dark Forest ESS): When $`\pi_{\text{ret}} < \pi_{\text{ret}}^{*,\text{EGT}}(1)`$ and strike flashes are stealthy such that $`f_H(\mathbf{e}_D) < f_D(\mathbf{e}_D)`$ (leading-order approximation $`q_{\text{exp}}^{\text{eff}}(1) \lesssim p_k \phi`$; exact boundary including $`b_{\text{res}}, c_s, r_0`$, and $`\nu_D^2`$ simultaneous preemption occurs at $`q_{\text{exp}}^{\text{eff}}(1) \approx 0.220`$, $`\xi_{\text{flash}} \approx 0.042`$), **Hunter ($`D`$) is the unique global strict ESS** ($`\mathbf{x}^* = [0, 0, 1, 0]`$).*
2. *(Quiet Forest vs. Bounded-Rational Flash-Deterred Mix): At high flash visibility ($`\xi_{\text{flash}} \ge 0.12`$):*
   - *Against **Blind Berserkers**, firing is suicidal, so Hiders invade $`D`$ into a radio-silent **Quiet Forest ($`H+D`$)** ($`H = 86.5\%, D = 13.5\%, C = 0\%`$).*
   - *Against **Bounded-Rational QRE Hunters ($`\tau_{\text{br}} = 0.25`$)** with high deterrence upkeep ($`c_d = 1.5, g = 3.0`$, Fig. 3A), third-party flash transparency self-deters Hunters along the strike-indifference manifold, crowding out expensive Sentinels ($`S \to 0`$) and stabilizing a **Flash-Deterred Quiet Forest** dominated by Hiders ($`H = 70\text{–}84\%, D = 14\text{–}29\%`$, with a small $`C = 0.5\text{–}3\%`$ trickle sustained by $`\mu = 10^{-4}`$ in a low-amplitude `0.030` sliding oscillation; at $`\mu = 0`$, $`C \to 0\%`$ cleanly). Conversely, sharpening Hunter rationality toward $`\tau_{\text{br}} \to 0`$ suppresses residual firing enough for Open Cooperators ($`C`$) to overtake Hiders (Table 6.2).*
3. *(Cosmic MAD Armed Peace — Deterrence–Predator Symbiosis): When deterrence is credible ($`\pi_{\text{ret}} \ge \pi_{\text{ret}}^{*,\text{EGT}}(0) = 0.1680`$), flashes are low ($`\xi_{\text{flash}} \lesssim 0.11`$), and upkeep exceeds mutual trade ($`\nu_S^2 g = 1.08 < c_d = 1.5`$), the system converges to a **stable polymorphic Armed Peace ($`S+D`$)** ($`S = 92.8\%, D = 7.1\%`$) where the $`7.1\%`$ Hunter minority suppresses free-riding disarmament ($`C = 0\%`$).*
4. *(Heteroclinic Boundary Cycle vs. Mutation-Stabilized Limit Cycle): When deterrence is both credible and net-productive ($`\nu_S^2 g = 1.80 > c_d = 0.6`$, Fig. 3B) and $`\xi_{\text{flash}}`$ lies below the Hopf bifurcation ($`\xi_{\text{flash}} < \xi_{\text{Hopf}} \approx 0.075`$ at $`\mu = 10^{-4}`$; $`\approx 0.082`$ at $`\mu = 0`$), the cyclic dominance triad $`S \to C \to D \to S`$ produces:*
   - *At $`\mu = 0`$: an **attracting heteroclinic boundary cycle** with exponentially lengthening dwell times (consecutive $`x_C`$ peaks at $`\tau = 157.8, 376.6, 692.4, 1164.2, 1887.4`$, approaching $`x_C = 0.940, 0.985, 0.998, 0.99994, 1.000`$).*
   - *At $`\mu = 10^{-4}`$: a **mutation-stabilized finite-period relaxation limit cycle** (Fig. 4D, $`x_C`$ peaking regularly near $`48\%`$).*
5. *(Post-Hopf 3-Strategy Deterrent Coexistence $`C+D+S`$ & Berserker Failure): Above the Hopf bifurcation ($`\xi_{\text{flash}} \ge 0.075`$ in Fig. 3B, `63.5%` of phase space), oscillations damp cleanly into a **static 3-strategy $`C+D+S`$ fixed point** ($`C \approx 10.5\text{–}11.9\%, D \approx 2.2\%, S \approx 85.9\text{–}87.3\%`$). Notice that a Hunter-free $`C+S`$ equilibrium is mathematically impossible (since $`C`$ strictly dominates $`S`$ at $`x_D = 0`$): the $`2.2\%`$ Hunter minority is structurally indispensable to sustain open Cooperators alongside Sentinels! In the extreme bottom-right corner of Fig. 3B ($`\pi_{\text{ret}} = 0, \xi_{\text{flash}} \in [0.287, 0.300]`$), high cooperative gain ($`g = 5.0`$) plus extreme flash deterrence produces a Cooperator-dominated **Flash-Deterred Open Mix ($`C+D`$)** ($`C = 88.2\%, D = 11.3\%, S \approx 0\%`$). Finally, against **Blind Berserkers** at low $`\xi_{\text{flash}}`$, Sentinels fail completely and Pure Dark Forest ($`D = 100\%`$) reasserts global ESS dominance even at $`\pi_{\text{ret}} = 0.85`$.*

| Scenario (All at Consistent $`\phi_{\text{base}} = 0.18`$, $`\mu = 10^{-4}`$, $`\tau_{\max} = 2{,}500`$) | Parameters | True Maynard Smith ESS | Asymptotic Mean $`[x_C, x_H, x_D, x_S]`$ | Tail Std Dev | Classified Attractor |
| :--- | :--- | :---: | :---: | :---: | :--- |
| 1. Stealth Strikes, Weak MAD | $`\xi=0.005, \pi=0.05`$, QRE $`\tau_{\text{br}}=0.25`$ | $`\{D\}`$ | $`[0.000, 0.000, \mathbf{1.000}, 0.000]`$ | $`[0, 0, 0, 0]`$ | **Pure Dark Forest ($`D`$)** |
| 2a. Visible Flashes vs. Blind Hunters | $`\xi=0.25, \pi=0.05`$, `blind` | $`\emptyset`$ | $`[0.000, \mathbf{0.865}, 0.135, 0.000]`$ | $`[0, 0, 0, 0]`$ | **Quiet Forest ($`H+D`$)** |
| 2b. Visible Flashes vs. QRE Hunters | $`\xi=0.25, \pi=0.05`$, QRE $`\tau_{\text{br}}=0.25`$ | $`\emptyset`$ | $`[0.021, \mathbf{0.838}, 0.140, 0.000]`$ | $`[0.011, 0.010, 0.001, 0]`$ | **Flash Quiet Mix ($`C+H+D`$)**\* |
| 3. High-Cost Credible MAD | $`\xi=0.01, \pi=0.80, c_d=1.5, g=3`$ | $`\emptyset`$ | $`[0.000, 0.001, 0.071, \mathbf{0.928}]`$ | $`[0, 0, 0, 0]`$ | **Cosmic MAD ($`S+D`$)** |
| 4a. Efficient MAD (Pre-Hopf) | $`\xi=0.01, \pi=0.80, c_d=0.6, g=5`$ | $`\emptyset`$ | $`[0.084, 0.000, 0.022, \mathbf{0.894}]`$ | $`[0.131, 0, 0.035, 0.135]`$ | **Cyclic Era ($`S \to C \to D \to S`$)** |
| 4b. Efficient MAD (Post-Hopf) | $`\xi=0.15, \pi=0.80, c_d=0.6, g=5`$ | $`\emptyset`$ | $`[0.105, 0.000, 0.022, \mathbf{0.873}]`$ | $`[0, 0, 0, 0]`$ | **Deterrent Coexistence ($`C+D+S`$)** |
| 5. Blind Berserkers vs. Strong MAD | $`\xi=0.01, \pi=0.85`$, `blind` | $`\{D\}`$ | $`[0.000, 0.000, \mathbf{1.000}, 0.000]`$ | $`[0, 0, 0, 0]`$ | **Pure Dark Forest ($`D`$)** |

*Table 6.1: Complete asymptotic EGT summary computed at uniform $`\phi_{\text{base}} = 0.18`$ directly inside [run_experiments.py](src/run_experiments.py). \*Row 2b is a bounded-rational QRE ($`\tau_{\text{br}} = 0.25`$) small-amplitude sliding oscillation (`amp = 0.034` at $`\tau = 2{,}500`$; `0.030` at $`\tau = 4{,}000`$) that flips to Cooperator-dominated (`63.2% C`) as $`\tau_{\text{br}} \to 0.01`$ (Table 6.2).*

![Figure 3: Asymptotic Evolutionary Phase Atlas](figures/fig3_egt_phase_atlas.png)

*Figure 3: Asymptotically converged ($`24 \times 24 = 576`$ RK4 runs/panel, $`\tau_{\max} = 2{,}200`$ with adaptive continuation up to $`\tau = 10{,}200`$ on slow boundary cells) Phase Atlas for **bounded-rational QRE logit Hunters ($`\tau_{\text{br}} = 0.25`$)**. White dashed lines plot the dynamically computed exact threshold $`\pi_{\text{ret}}^{*,\text{EGT}}(0) = 0.1680`$; below it, endogenous flash exposure curves the Pure Dark Forest corner downward. **(A)** High upkeep ($`c_d=1.5, g=3.0`$): `34.7%` Cosmic MAD ($`S+D`$), `63.5%` Flash-Deterred / Quiet Forest (`45.8%` $`C+H+D`$, `16.7%` $`H+D`$ including the fully converged $`\xi = 0.1174`$ column, `1.0%` Stealth Mix), `1.7%` Pure Dark Forest. **(B)** Efficient deterrence ($`c_d=0.6, g=5.0`$): `19.8%` Cyclic Eras ($`\xi < 0.075`$), `63.5%` Post-Hopf Deterrent Coexistence ($`C+D+S`$), `11.3%` lower Cosmic MAD band ($`S+D`$), `3.3%` Quiet/Stealth/Mix (`2.1%` $`H+D`$, `1.0%` Stealth Mix, `0.2%` $`C+H+D`$), `1.7%` Pure Dark Forest, and `0.3%` (`2` bottom-right lime-green cells at $`\pi_{\text{ret}} = 0, \xi \ge 0.287`$) Flash-Deterred Open Mix ($`C+D`$, $`C = 88.2\%, D = 11.3\%, S \approx 0\%`$).*

![Figure 4: Evolutionary Replicator Trajectories](figures/fig4_replicator_trajectories.png)

*Figure 4: Canonical evolutionary trajectories at uniform $`\phi_{\text{base}} = 0.18`$ from $`[0.25, 0.25, 0.25, 0.25]`$. Panel D displays the $`\mu = 10^{-4}`$ mutation-stabilized periodic wave; at $`\mu = 0`$, consecutive $`x_C`$ peaks diverge asymptotically along the boundary heteroclinic cycle.*

---

## Chapter 7: Strictly Causal Spatial Relativistic ABM & Reduced-Form Weaponized Commons

### 7.1 Impact-Local 2D Relativistic Light-Cone Simulation

To validate our theory in physical spacetime without non-local shortcuts, [cosmic_abm.py](src/cosmic_abm.py) simulates a $`1{,}000 \times 1{,}000\text{ ly}`$ galactic disk over $`T = 2{,}000\text{ yr}`$ enforcing four strict physical invariants:
1. **Strict Causal Light-Cone Queue:** Every passive detection, strike impact ($`v_s = 0.85c`$), retaliatory counter-strike, and third-party strike flash is verified against $`t_{\text{arrive}} - t_{\text{emit}} \ge d_{ij}/c - 10^{-7}`$ (`349,176` checks across 150 ensemble runs + `2,105` in Figure 5B's unified snapshot, **zero violations**).
2. **Impact-Local Habitability Depletion:** Global usable matter-energy $`M(t)`$ is decremented **exclusively upon `STRIKE_IMPACT`** (never instantaneously at strike launch).
3. **Binding Axiom 2 Scarcity:** Calibrated at $`M_{\text{total}} = 480, R(0) = 1.0, g_R = 0.0018\text{ yr}^{-1}`$, so thriving civilizations genuinely reach the cosmic carrying capacity and suffer real Axiom 2 scarcity attrition!
4. **Probabilistic Deterrence Perception & Honest Dual Visibility:** Hunters compare $`\pi_{\text{ret}}`$ against $`\pi_{\text{ret}}^{*,\text{EGT}}(0) = 0.168`$ with a realistic $`6\%`$ probing/miscalculation probability (generating live retaliatory strikes), and we track **both** open broadcasters (`C+G`) **and** total electromagnetically detectable civilizations (`C+S+G`, honestly accounting for deterrence-signaling Sentinels with $`\nu_S = 0.55`$!).

| Relativistic ABM Regime ($`N = 30`$ runs/regime) | Alive $`N(T)`$ | Lifespan (yr) | $`M(T)/M_0`$ | Open (`C+G`) % | **All EM (`C+S+G`) %** | Scarcity Kills | Retal. Kills | $`C`$ Surv. | $`H`$ Surv. | $`D`$ Surv. | $`S`$ Surv. | $`G`$ Surv. |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **1. Dark Forest** ($`\xi=0.01, \pi=0.05`$) | 19.43 | 721.5 | 0.877 | **9.9%** | **22.7%** | 0.3 | 0.5 | $`10.0 \pm 1.3\%`$ | **$`51.1 \pm 1.8\%`$** | $`32.5 \pm 2.0\%`$ | $`13.0 \pm 1.5\%`$ | — |
| **2. Quiet Forest** ($`\xi=0.65, \pi=0.05`$) | 20.33 | 688.8 | 0.901 | 11.3% | 27.0% | 0.1 | 0.5 | $`13.6 \pm 1.6\%`$ | **$`64.6 \pm 2.0\%`$** | **$`16.2 \pm 1.2\%`$** | $`17.7 \pm 1.3\%`$ | — |
| **3. Cosmic MAD** ($`\xi=0.01, \pi=0.85`$) | **22.07** | **930.1** | **0.911** | **7.0%** | **53.0%** | **7.6** | **1.9** | $`8.8 \pm 1.5\%`$ | $`33.8 \pm 1.7\%`$ | $`23.6 \pm 1.6\%`$ | **$`54.1 \pm 1.6\%`$** | — |
| **4. Grabby Hegemony** ($`6\%\, G`$, lead $`+3`$) | 11.17 | 618.4 | 0.899 | **23.6%** | **46.7%** | 0.6 | 0.7 | $`7.7 \pm 1.8\%`$ | $`19.9 \pm 2.8\%`$ | $`13.9 \pm 1.9\%`$ | $`19.3 \pm 2.8\%`$ | $`14.7 \pm 3.0\%`$ |
| **5. Weaponized Commons** ($`\delta_M = 0.007`$) | **0.00** | 630.1 | **0.000** | **0.0%** | **0.0%** | **18.4** | 0.5 | $`0.0\%`$ | $`0.0\%`$ | $`0.0\%`$ | $`0.0\%`$ | — |

*Table 7.1: Strictly causal impact-local Monte Carlo ABM ensembles ($`\pm 1\text{ SE}`$; `349,176` causality checks passed).*

Four key empirical findings emerge from Table 7.1:
- **Crucial Visibility Distinction (Correcting a Common Misconception):** While Cosmic MAD suppresses naive broadcasters (`C+G = 7.0%`), active Sentinel deterrence signaling pushes **total electromagnetic visibility (`C+S+G`) to `53.0%`**—versus only `22.7%` in Dark Forest! Thus, *true* near-total galactic silence points toward Dark Forest / Quiet Forest (or post-scarcity hysteresis), NOT toward a Sentinel-dominated Cosmic MAD universe.
- **Binding Axiom 2 Scarcity Under Peace:** Saving Sentinels from strikes in Cosmic MAD (`ret_k = 1.9` live retaliations from miscalculated probes) allows the population to expand directly into the finite Axiom 2 ceiling (`scarc_k = 7.6` resource-scarcity kills, tempering Sentinel survival to `54.1%`—still $`6.1\times`$ higher than Cooperators and $`2.3\times`$ higher than Hunters!).
- **Strike-Flash Self-Limitation:** Visible flashes ($`\xi = 0.65`$) cut Hunter survival in half (`32.5% -> 16.2%`) and raise Hider survival to `64.6%` ($`4.0\times`$ Hunters).
- **Grabby Engulfment & Commons Collapse:** Just $`6\%`$ early-mover Grabby Hegemons slash Sentinel survival (`54.1% -> 19.3%`) while raising open broadcaster/Dyson visibility to `23.6%` ($`2.38\times`$ Dark Forest; $`3.37\times`$ Cosmic MAD). High-destructiveness strikes ($`\delta_M = 0.007`$) drive total extinction (`alive = 0.00`, `M = 0.000`).

![Figure 5: Strictly Causal Relativistic ABM Results](figures/fig5_relativistic_abm.png)

*Figure 5: **(A)** Ensemble strategy survival rates ($`\pm 1\text{ SE}`$, $`N=30`$ runs/regime). **(B)** Unified strictly causal ABM snapshot (`seed = 706`, `2,105` causality checks, live Grabby Hegemon bubble expanding in the southeast alongside surviving Hiders, Sentinels, Hunters, a lone Cooperator, and gold/red strike arcs).*

### 7.2 Reduced-Form Dynamical Model of the Weaponized Cosmological Commons

To isolate the macro-externality when strikes irreversibly destroy usable cosmic matter-energy ($`\Delta M_{\text{deg}} > 0`$ per strike), we analyze a **reduced-form 3-ODE coupled dynamical system** over $`(M(t), N(t), R_{\text{civ}}(t))`$ using an **identical birth law** across all three regimes (emergence strictly inside unused habitable capacity $`M - R_{\text{tot}} > 0`$), with scarcity index $`\rho = \min\!\big(2, \frac{N R_{\text{civ}}}{\max(M, 10^{-6})}\big)`$ and overload $`\omega = \max(0, \rho - 1)`$:

```math
\dot{M} = -\Delta M_{\text{deg}}\,\Sigma(N, M, \rho), \qquad \dot{N} = \beta\,\max\!\left(0, \frac{M - N R_{\text{civ}}}{M_0}\right) - p_k\,\Sigma - \mu_{\text{starv}}\,\omega N,
```

```math
\dot{R}_{\text{civ}} = \begin{cases} g_R R_{\text{civ}}\,\max(0, 1 - 0.5\,\omega) & \text{(Axiom 2 active: Uncoordinated Strikes or Cooperative Restraint)}, \\ g_R R_{\text{civ}}\,(1 - R_{\text{civ}}/R_{\text{cap}}) & \text{(Intensive Escape: Axiom 2 relaxed, } R_{\text{cap}} = 10.0\text{)}, \end{cases}
```

where uncoordinated myopic strikes follow the reduced-form scarcity-amplified hazard $`\Sigma = N \sigma_0(1 + \alpha\rho^2)\,\mathbf{1}_{\{N > 1,\; M > 10^{-3}\}}`$ (capturing the qualitative commons externality where each civilization ignores $`(N-1)\Delta M_{\text{deg}}`$; $`\Sigma \equiv 0`$ under Cooperative Restraint and Intensive Escape). Under identical parameters ($`M_0 = 1{,}000, N_0 = 40, R_0 = 2.0, g_R = 0.012, \Delta M_{\text{deg}} = 14, \sigma_0 = 0.025, \alpha = 4, p_k = 0.85, \beta = 0.10, \mu_{\text{starv}} = 0.18`$):
- **Uncoordinated Strikes:** collapses $`M`$ from $`1{,}000 \to 214.6`$ and $`N`$ from $`40 \to 1.02`$ via $`56.1`$ strikes.
- **Cooperative Restraint:** preserves $`M = 1{,}000`$, rising smoothly until Axiom 2 saturation at $`t \approx 190`$ bends $`N`$ down to $`27.30`$.
- **Intensive Escape (Axiom 2 Relaxed):** preserves $`M = 1{,}000`$ and grows stably to $`N = 58.20`$ with zero scarcity collapse.

---

## Chapter 8: Impossibility, Escape Hatches, and True Post-Scarcity ESS Bistability

### 8.1 Theorem 8.1: Impossibility of Perpetual Unconstrained Multi-Civilization Peace

Separating physical post-$`t^*`$ rivalrous crowding from pre-$`t^*`$ decentralized strategic instability eliminates circularity and clarifies exactly what is impossible:

**Theorem 8.1 (Two-Part Cosmic Impossibility Theorem).** *Consider $`N \ge 2`$ civilizations in $`\Gamma`$:*
1. *(Part I — Post-$`t^*`$ Physical Rivalrousness): Under Axiom 2 (unconstrained exponential growth $`R_i' = g_i R_i > 0`$ vs. finite $`M_{\text{total}} < \infty`$), while a solitary civilization ($`N = 1`$) saturates peacefully at $`M_{\text{total}}`$, for $`N \ge 2`$ **no resource allocation rule—centralized or decentralized—can simultaneously maintain unconstrained expansion and physical budget balance $`\sum R_i \le M_{\text{total}}`$ beyond $`t^*`$** (Lemma 1.2).*
2. *(Part II — Pre-$`t^*`$ Decentralized Voluntary Instability): Prior to $`t^*`$, under (C1) strict Axiom 1 ($`L \to \infty`$), (C2) positive future scarcity/betrayal hazard ($`\phi > 0`$, ensuring $`\pi_{\text{ret}}^* > 0`$), (C3) relativistic separation $`d_{ij} > 0`$, (C4) symmetric technological singularities ($`\lambda > 0`$), and (C5) anarchy with stealthy first-strike dominance ($`p_k \to 1, p_0 \to 1, q_{\text{exp}} \to 0, \pi_{\text{ret}} < \pi_{\text{ret}}^*`$), **Theorem 3.2b derives $`d_{\text{coop}}^{*,\text{A1}} = 0 < d_{ij}`$** (non-circularly!), while Proposition 2.1 and Theorems 2.1–2.2 show that neither non-binding relativistic messaging nor voluntary restraint sustains $`(P, P)`$ as a Bayesian Incentive-Compatible equilibrium at all (under (C5), $`\phi > Q_1(K, P)`$ makes Strike $`K`$ strictly dominant; even in the Stag Hunt sub-regime $`\phi < Q_1(K, P)`$ with $`\mathcal{R}_{\text{RD}} < \frac{1}{1-\varepsilon}`$, Theorem 2.1 forces unique collapse to $`K`$).*

### 8.2 Theorem 8.2: Structural Classification of Escape Hatches

Theorem 8.1 separates **true long-run coexistence** (requiring relaxing Axiom 2) from **pre-$`t^*`$ strategic stabilizers** (which prevent Dark Forest strikes prior to resource saturation or enforce armed stalemate):

| Escape Mechanism | Scope & Condition Relaxed | Resulting Strategic Regime | Remaining Vulnerability |
| :--- | :--- | :--- | :--- |
| **1. Intensive / Bounded Growth (Transcension)** | **Long-Run Escape** — Relaxes Axiom 2 ($`R_i \le \bar{R}_i, \sum \bar{R}_i \le M_{\text{total}}`$) | Post-Scarcity Cooperation ($`t^* = \infty`$) | **True ESS Bistability Trap** when $`c_C > 0`$ (Theorem 8.3!) |
| **2. Local Relativistic Federation** | **Pre-$`t^*`$ Stabilizer** — $`d_{ij} \le d_{\text{coop}}^{*,\text{A1}}`$ (Theorem 3.2b) + credible off-path punishment | Federated Grim-Trigger Peace | Still collides at $`t^*`$ unless paired with Escape 1; shrinks as $`1/\lambda_{\text{tech}}`$ |
| **3. Dispersed Defense / Cosmic MAD** | **Pre-$`t^*`$ Stabilizer** — $`p_k \ll 1`$ or $`\pi_{\text{ret}} \ge \pi_{\text{ret}}^*`$ | Cosmic MAD ($`S+D`$) / Post-Hopf $`C+D+S`$ | Fails vs. blind Berserkers & counter-deterrence; eventually hits $`t^*`$ |
| **4. Physical Anti-Stealth Transparency** | **Pre-$`t^*`$ Stabilizer** — High $`\xi_{\text{flash}}`$ | Quiet / Flash-Deterred Forest ($`H \approx 70\text{–}86\%`$) | Suppresses strikes; still silent & faces $`t^*`$ unless paired with Escape 1 |
| **5. Grabby Singleton Hegemony** | **Anarchy Elimination** — Reduces $`N \to 1`$ inside causal cone | Solitary Saturation at $`M_{\text{total}}`$ | **Not peaceful coexistence:** physically engulfs/forecloses rivals |

### 8.3 Theorem 8.3: Post-Scarcity ESS Bistability ($`c_C > 0`$) vs. Zero-Cost Metastability ($`c_C = 0`$)

Suppose **Escape Hatch 1** succeeds—civilizations transition to intensive computation so scarcity hazard drops to $`\phi = 0.002`$—while legacy/ideological Hunters (`blind`) still linger from an ancient Dark Forest epoch. Does the galaxy recover open cooperation ($`C = 100\%`$)?

**Theorem 8.3 (Broadcast-Cost Threshold for True Post-Scarcity Hysteresis).** *Consider the exact $`\mu = 0`$ replicator dynamics on the $`(C, H, D)`$ face in post-scarcity ($`\phi = 0.002, q_0 = 0.01, \xi_{\text{flash}} = 0.02, \nu_C = 0.90, g = 3.0`$):*
1. *(Zero Broadcast Cost, $`c_C = 0`$ — NOT a True ESS Trap): When broadcasting is costless, $`A_{CH} = A_{HH} = -0.20`$ while $`A_{CC} = 2.50 > -0.20 = A_{HC}`$, strictly violating Maynard Smith's second-order ESS condition. Because $`f_D - f_H < 0`$ strictly along the entire $`(H, D)`$ edge, $`x_D(t) \to 0`$ exponentially with $`\int_0^\infty x_D(t)\,dt < \infty`$. In the exact $`\mu = 0`$ continuous ODE, $`x_C(t)`$ never reaches zero and **100% of interior trajectories eventually rebound to $`C = 100\%`$** (exhibiting only a finite-time metastable dark age—permanent trapping requires discrete finite-population extinction or persistent Hunter mutation $`\mu > 0`$).*
2. *(Positive Broadcast Cost, $`c_C > 0`$ — Genuine Permanent ESS Bistability): For **any** strictly positive active beacon upkeep cost $`0 < c_C < \nu_C g`$, we have $`A_{CH} = -c_C - \phi L < -\phi L = A_{HH}`$ and $`A_{CC} > A_{HC}`$. Hence **BOTH $`C`$ and $`H`$ are strict first-order Maynard Smith ESSs**, separated along the $`(C, H)`$ edge by an exact unstable saddle at:*

   $`\displaystyle x_C^* = \frac{c_C}{\nu_C g}.`$

   *For modest upkeep $`c_C = 0.4`$ ($`x_C^* = 14.81\%`$, exact $`\mu = 0`$), even a tiny legacy Hunter minority pushes $`x_C(t)`$ below the separatrix before $`D`$ vanishes—with **zero** interior trajectories recovering Open Cooperation once $`x_D(0) > x_D^{\max} = 4.35\%`$! Integrating the exact bisected 2D separatrix $`x_C^*(x_D)`$ over the simplex interior (`120` quadrature slices, `tol = 1e-5`, cross-checked by an equal-area `50 × 50` interior midpoint grid giving `3.59% / 96.41%`) establishes the exact continuous 2D Lebesgue basin areas: **`96.39%` Permanent Silence ESS ($`H = 100\%`$)** versus only **`3.61%` Open Galactic Cooperation ESS ($`C = 100\%`$)**!*

![Figure 6: Weaponized Commons and True Post-Scarcity ESS Bistability](figures/fig6_commons_hysteresis.png)

*Figure 6: **(A)** Reduced-form Weaponized Commons trajectories under an identical unused-capacity birth law across all three modes. **(B)** Exact $`\mu = 0`$ post-scarcity ESS bistability basin at $`c_C = 0.4, \phi = 0.002`$ with exact continuous 2D separatrix curve (white): **`96.39%`** of the simplex interior locks permanently into the strict $`H`$ ESS (100% trapped for $`x_D(0) > 4.35\%`$), leaving only **`3.61%`** in the Open Cooperation ESS basin anchored at the exact analytical edge saddle $`x_C^* = 14.81\%`$.*

---

## Chapter 9: Falsifiable Astrobiological & SETI/METI Policy Implications

1. **Observational Discriminants Across Cosmic Regimes:**
   - **Dark Forest vs. Quiet Forest:** Both produce low active-emitter skies (`9.9%–11.3%` open broadcasters; `22.7%–27.0%` total EM in Table 7.1); Dark Forest predicts frequent transient high-energy cleansing anomalies, whereas Quiet Forest predicts stealth suppression without high-flash cascades.
   - **Cosmic MAD vs. Dark Forest (Observational Asymmetry):** Because credible deterrence requires visible Sentinel signaling ($`\nu_S = 0.55`$), a MAD-stabilized galaxy is **NOT radio-silent** (`53.0%` total EM detectability in Table 7.1)—meaning the observed empirical Great Silence argues *against* a dense nearby Sentinel MAD network and points instead toward Dark Forest, Quiet Forest, Grabby sparsity, or Post-Scarcity ESS Hysteresis ($`c_C > 0`$).
   - **Grabby Singleton Hegemony:** Falsifiable via mid-infrared Type III Dyson waste-heat anomalies and expanding star-formation voids (`23.6%` open visibility, `46.7%` total EM).
2. **Stage-Based SETI/METI Policy Prescription:**
   - **Stage 1 (Single-planet, $`p_k \approx 1, \pi_{\text{ret}} = 0`$ — Earth today):** Passive SETI weakly dominates non-listening across every regime; active high-power METI faces unbounded asymmetric downside (Theorem 5.1) compounded on Earth by the **Unilateralist's Curse** (no binding international treaty preventing small groups from broadcasting).
   - **Stage 2 (Multi-star dispersed redundancy, $`p_k \ll 1`$, or verifiable automated deterrence):** Silence ceases to be universally dominant; Deterrence by Denial (interstellar diaspora), local federation ($`d \le d_{\text{coop}}^{*,\text{A1}}`$), or Mask-Off expansion can mathematically outperform hiding.

---

## Chapter 10: Limitations & Open Frontiers

1. **Thermodynamic Anti-Stealth Floors:** Second-law waste heat bounds $`\nu_H(K)`$ from below for Kardashev Type II+ civilizations, potentially driving mature eras rightward in Figure 3 toward Flash-Deterred Quiet Forest or Post-Hopf $`C+D+S`$ coexistence.
2. **Cosmological Dark-Energy Decoupling:** Accelerated expansion ($`\Lambda > 0`$) shrinks causally reachable $`N_{\text{obs}}`$ while imposing an absolute de Sitter matter-energy ceiling $`M_{\text{total}}(t)`$.
3. **3D Spiral-Arm Network Games & Coalitional Core Stability:** Extending our 2D disk ABM to realistic 3D galactic potentials and explicit multi-star alliance formation inside $`d_{\text{coop}}^{*,\text{A1}}`$.
4. **Non-Axiom-1 Post-Biological Decision Theories:** Analyzing shared-weight machine intelligences or evidential/functional decision theories across algorithmic copies.

---

## Appendix: Reproducibility & Computational Verification Ledger

All results are reproducible with zero external Python packages (Python 3.12+ standard library + Windows .NET `System.Drawing`):

- **Analytical Solvers (Ch. 1–5):** [game_solvers.py](src/game_solvers.py)
- **State-Dependent 4-Strategy QRE Replicator Engine (Ch. 6 & 8):** [evolutionary_dynamics.py](src/evolutionary_dynamics.py)
- **Impact-Local Relativistic ABM & Unified Commons (Ch. 7):** [cosmic_abm.py](src/cosmic_abm.py)
- **Master Sweep Runner & Saved Dataset:** [run_experiments.py](src/run_experiments.py) $`\to`$ [thesis_results.json](data/thesis_results.json)
- **16 Automated Theorem, ESS, QRE Sensitivity, RK4 Convergence, Continuous Separatrix & Causality Tests (`16/16` passing):** [test_models.py](src/test_models.py)
- **Dynamic Publication Figure Renderer:** [render_figures.ps1](src/render_figures.ps1)
