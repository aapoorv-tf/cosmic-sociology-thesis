# The Strategic Architecture of Cosmic Sociology

A game-theoretic treatise and zero-dependency computational research repository deriving the strategic phase space of interstellar civilization dynamics strictly from two axiomatic premises embedded in relativistic spacetime ($`v \le c`$):

1. **Axiom 1 (Lexicographic Primacy of Survival):** Survival strictly dominates all secondary welfare objectives.
2. **Axiom 2 (Unbounded Aspirational Growth vs. Finite Matter-Energy):** Civilizations continuously expand resource demand over time while total accessible matter-energy in the universe remains strictly finite.

Read the full mathematical treatise in **[THESIS.md](THESIS.md)** (complete with formal proofs, evolutionary phase atlases, strictly causal relativistic agent-based simulations, and 6 figures).

## Conclusions in Plain Language

In science fiction (*The Dark Forest*), those two simple rules are often treated as guaranteeing one bleak outcome: a pitch-black sniper arena where every alien civilization hides and shoots on sight. When we formalize both axioms with rigorous game theory, evolutionary dynamics, and light-speed-limited galaxy simulations, a richer and more nuanced picture emerges:

1. **The Dark Forest is not an automatic universal law—it is one of seven possible cosmic climates.** Depending on four physical "dials"—how fast technology leaps during light-speed communication delays, whether offense beats defense, how brightly weapon strikes flash to third-party observers, and how tight resource scarcity is—a galaxy can settle into **Pure Dark Forest**, a **Quiet / Flash-Deterred Forest**, **Local Neighborhood Federations**, **Cosmic Mutually Assured Destruction (MAD)**, **Boom-and-Bust Cyclic Eras** or **3-Way Deterrent Coexistence**, **Grabby Singleton Hegemony**, or **Weaponized-Commons Mutual Extinction**.
2. **For young, single-planet civilizations like Earth, staying silent at home still beats shouting.** Listening passively reveals nothing about where you live. Actively broadcasting high-power signals from your homeworld sends out an expanding sphere of detectability whose volume grows with the cube of elapsed time ($`t^3`$). Even if **99% of alien civilizations are peaceful** and only **1% are hunters**, 600-year survival odds for a high-power homeworld broadcaster fall to **2.59%**. Worse, predators can cheaply broadcast friendly bait from disposable decoy probes ("Honey-Pot Traps"), so receiving an apparently friendly signal never proves it is safe to reply from home.
3. **Credible deterrence can break the "Broken Telephone" suspicion trap—but a MAD galaxy is *not* silent.** Light-speed delays break trust when striking first is the safer gamble ("risk-dominant"). However, once mature civilizations deploy verifiable automated retaliation—**Cosmic Mutually Assured Destruction (MAD)**—restraint becomes safer than attacking even when survival stakes are infinite. Crucially, deterrence only works if rivals can *see* your dead-man's switch: in our spatial galaxy simulations, Cosmic MAD pushes total electromagnetic detectability to **53.0%** (versus **22.7%** in Dark Forest). That means our own quiet night sky actually argues *against* living beside a dense MAD Cold War, pointing instead toward stealth regimes, sparsity, or post-scarcity silence.
4. **Visible weapon flashes and "peaceful coexistence" hide surprising game-theoretic twists.**
   - If firing a weapon lights up the sky and exposes the shooter to nearby hunters, slightly noisy/bounded-rational hunters settle into a **Hider-dominated Quiet Forest** (~84% Hiders), whereas infinitely precise rational calculators shut off firing so abruptly that **open Cooperators overtake Hiders** (63% vs. 7%).
   - Even in the green "Deterrent Coexistence" zone where Sentinels (87%) and open Cooperators (11%) coexist statically, a **~2.2% Hunter minority is mathematically indispensable**—without predators, unarmed Cooperators save money on defense upkeep and crowd out Sentinels completely!
5. **Only giving up endless physical growth solves long-run crowding—yet historical trauma can lock silence in forever.** Exponential growth fills up even an astronomical resource endowment remarkably quickly: a sector starting 300 billion times larger than its civilizations saturates in just **2,244 years** at 1% annual growth. Long-run multi-civilization peace therefore requires relaxing Axiom 2 (transitioning to bounded, intensive growth). Even then, if running active beacons carries *any* modest ongoing energy upkeep, silence becomes a permanent evolutionary attractor: in our post-scarcity simulations, **96.39%** of possible starting galaxies remain permanently locked in radio silence—and **100%** are trapped if lingering legacy hunters ever exceeded **4.35%**.

## Key Formal Results

- **Relativistic Electronic Mail Collapse & Risk Dominance (Theorem 2.1):** Light-speed latency destroys common knowledge when preemption is risk-dominant, yet strong Cosmic Mutually Assured Destruction (MAD, $`\mathcal{R}_{\text{RD}} > \frac{1}{1-\varepsilon}`$) breaks the collapse even in the infinite survival-stake limit ($`L \to \infty`$).
- **Scale-Invariant Cooperation Horizon (Theorem 3.2b):** Under strict Axiom 1 ($`L \to \infty`$), relativistic latency and technological singularities induce a finite, closed-form Critical Cooperation Radius $`d_{\text{coop}}^{*,\text{A1}}`$.
- **4-Strategy QRE Replicator Ecology (Chapter 6):** Maps sharp bifurcations across Pure Dark Forest, Flash-Deterred Quiet Forest (quantifying bounded-rational QRE vs. exact-rational sliding-manifold sensitivity), Cosmic MAD ($`S+D`$), attracting heteroclinic cycles ($`S \to C \to D \to S`$), and post-Hopf 3-strategy Deterrent Coexistence ($`C+D+S`$).
- **Impact-Local Relativistic ABM & Post-Scarcity Bistability (Chapters 7–8):** `349,176` light-cone causality checks confirm dual electromagnetic visibility (`53.0%` total EM under Cosmic MAD vs. `22.7%` under Dark Forest) and exact continuous 2D separatrix bistability (`96.39%` Permanent Silence vs. `3.61%` Open Cooperation at $`c_C = 0.4`$, $`\mu = 0`$).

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
