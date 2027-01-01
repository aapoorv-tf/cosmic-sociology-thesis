# The Strategic Architecture of Cosmic Sociology

A game-theoretic treatise and zero-dependency computational research repository deriving the strategic phase space of interstellar civilization dynamics strictly from two axiomatic premises embedded in relativistic spacetime ($`v \le c`$):

1. **Axiom 1 (Lexicographic Primacy of Survival):** Survival strictly dominates all secondary welfare objectives.
2. **Axiom 2 (Unbounded Aspirational Growth vs. Finite Matter-Energy):** Civilizations continuously expand resource demand over time while total accessible matter-energy in the universe remains strictly finite.

Read the full treatise in **[THESIS.md](THESIS.md)** (complete with mathematical proofs, evolutionary phase atlases, strictly causal relativistic agent-based simulations, and 6 publication figures).

## Core Findings

- **The Dark Forest is one phase, not a universal law:** Interstellar strategic dynamics partition across **seven distinct dynamical regimes**—*Pure Dark Forest*, *Quiet / Flash-Deterred Forest*, *Relativistic Local Federation*, *Cosmic MAD (Armed Peace)*, *Deterrent Coexistence ($`C+D+S`$) & Mutation-Stabilized Heteroclinic Cycles*, *Grabby Singleton Hegemony*, and *Weaponized-Commons Mutual Extinction*.
- **Relativistic Electronic Mail Collapse & Risk Dominance (Theorem 2.1):** Light-speed latency destroys common knowledge when preemption is risk-dominant, yet strong Cosmic MAD ($`\mathcal{R}_{\text{RD}} > \frac{1}{1-\varepsilon}`$) breaks the collapse even in the infinite survival-stake limit ($`L \to \infty`$).
- **Scale-Invariant Cooperation Horizon (Theorem 3.2b):** Under strict Axiom 1 ($`L \to \infty`$), relativistic latency and technological singularities induce a finite, closed-form Critical Cooperation Radius $`d_{\text{coop}}^{*,\text{A1}}`$.
- **4-Strategy QRE Replicator Ecology (Chapter 6):** Reveals sharp bifurcations across Pure Dark Forest, Flash-Deterred Quiet Forest (highlighting bounded-rationality QRE vs. exact-rational sliding-manifold sensitivity), Cosmic MAD ($`S+D`$), attracting heteroclinic cycles ($`S \to C \to D \to S`$), and post-Hopf 3-strategy Deterrent Coexistence ($`C+D+S`$).
- **Impact-Local Relativistic ABM & Post-Scarcity Bistability (Chapters 7–8):** `349,176` light-cone causality checks confirm that Cosmic MAD is electromagnetically bright (`53.0%` total EM visibility), while even after relaxing Axiom 2, any positive active-broadcast upkeep ($`c_C = 0.4`$) permanently locks **`96.39%`** of the continuous 2D post-scarcity simplex into radio silence (`3.61%` Open Cooperation).

## Repository Structure

```text
cosmic-sociology-thesis/
├── README.md
├── THESIS.md                      # Complete game-theoretic treatise with embedded figures
├── src/
│   ├── game_solvers.py            # Exact analytical & numerical solvers (Theorems 1–5)
│   ├── evolutionary_dynamics.py   # 4-strategy QRE replicator ecology & separatrix quadrature (Ch. 6 & 8)
│   ├── cosmic_abm.py              # Impact-local 2D relativistic light-cone ABM & Commons ODE (Ch. 7)
│   ├── run_experiments.py         # Master parameter sweep & Monte Carlo runner
│   ├── print_summary_tables.py    # Summary table & verification statistics extractor
│   ├── test_models.py             # 16 automated theorem, ESS, QRE, separatrix & causality tests
│   ├── audit_thesis.py            # Portable LaTeX, link, and figure integrity checker
│   └── render_figures.ps1         # Dynamic high-DPI publication figure renderer (System.Drawing)
├── data/
│   └── thesis_results.json        # Saved reproducible simulation & sweep dataset
└── figures/
    ├── fig1_foundations.png
    ├── fig2_deterrence_silence.png
    ├── fig3_egt_phase_atlas.png
    ├── fig4_replicator_trajectories.png
    ├── fig5_relativistic_abm.png
    └── fig6_commons_hysteresis.png
```

## Reproducing All Results

Zero external Python packages are required (Python 3.12+ standard library; Windows `.NET System.Drawing` for figure rendering):

```powershell
# 1. Verify all 16 mathematical theorem, ESS, QRE, separatrix & causality tests
python src\test_models.py

# 2. Run all parameter sweeps and Monte Carlo relativistic ABM ensembles
python src\run_experiments.py

# 3. Print exact summary tables from saved results
python src\print_summary_tables.py

# 4. Dynamically re-render all 6 high-DPI figures
powershell -ExecutionPolicy Bypass -File src\render_figures.ps1

# 5. Run structural LaTeX, link, and figure audit on THESIS.md
python src\audit_thesis.py
```
