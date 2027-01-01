"""
Master Experiment & Parameter Sweep Runner for Cosmic Sociology Thesis
======================================================================
Reproducible experiment pipeline producing ../data/thesis_results.json:
  1. Fig 1A: Exact Skellam overtake curves + relativistic strike-transit lag
     (Theorem 2.2) and unified O(L) Relativistic Email Game table (Theorem 2.1).
  2. Fig 1B: Strict Axiom 1 scale-invariant Critical Cooperation Radius
     d_coop*^{A1} (Theorem 3.2b) + finite-punishment comparison (Theorem 3.2a).
  3. Fig 2A & 2B: Cosmic MAD Deterrence surface (Theorem 4.1), exact 126-ly
     matched 3D & 2D Great Silence curves (Theorem 5.1), and consistent clamped
     Grabby Mask-Off table (Theorem 5.2, x_G = 0.20, x_D = 0.10, nu_loc = 0.85).
  4. Fig 3: Asymptotically converged (t_max = 2200) 24x24 EGT Phase Atlases
     with exact dynamically computed pi_star_egt(0) = 0.1680 and true Hopf
     bifurcation (~0.075-0.085).
  5. Fig 4 & Table 6.1: All canonical trajectories at consistent phi_base = 0.18
     (including blind Berserkers & mu=0 heteroclinic divergence check).
  6. Fig 5: 30-run strictly causal relativistic ABM ensembles (impact-time M
     depletion, binding scarcity, dual EM visibility) + unified snapshot.
  7. Fig 6: Unified-birth-law Reduced-Form Commons ODE + true mu=0 permanent
     Post-Scarcity ESS Bistability Basin (c_C = 0.4, t_max = 2500) contrasted
     against c_C = 0.0 zero-cost metastability.
"""

from __future__ import annotations

import json
import math
import time
from pathlib import Path
from typing import Dict, List

from cosmic_abm import (
    ABMParams,
    CommonsParams,
    run_abm_ensemble,
    run_relativistic_abm,
    simulate_weaponized_commons,
)
from evolutionary_dynamics import (
    EGTParams,
    analyze_vertices,
    compute_bistability_separatrix_area,
    egt_deterrence_threshold,
    integrate_replicator,
    sweep_egt_phase_diagram,
)
from game_solvers import (
    CosmicStageParams,
    broadcast_survival_probability,
    critical_cooperation_radius_axiom1,
    critical_cooperation_radius_finite,
    deterrence_threshold,
    grabby_mask_off_threshold,
    poisson_tech_overtake_prob,
    preventive_war_relativistic,
    relativistic_email_game_analysis,
    repeated_game_values_axiom1,
    swordholder_bayesian_equilibrium,
)


def linspace(lo: float, hi: float, n: int) -> List[float]:
    if n == 1:
        return [lo]
    step = (hi - lo) / (n - 1)
    return [lo + i * step for i in range(n)]


def logspace(lo_exp: float, hi_exp: float, n: int) -> List[float]:
    return [10.0 ** e for e in linspace(lo_exp, hi_exp, n)]


def main() -> None:
    t0 = time.time()
    out_dir = Path(__file__).resolve().parent.parent / "data"
    out_dir.mkdir(parents=True, exist_ok=True)
    results: Dict[str, object] = {}

    # ------------------------------------------------------------------
    # 1. Figure 1: Commitment Breakdown (Thm 2.1, 2.2) & d_coop*^{A1} (Thm 3.2b)
    # ------------------------------------------------------------------
    print("[1/6] Running Relativistic Commitment, Email Game & Axiom-1 Cooperation Radius...", flush=True)
    kappa_vals = linspace(0.01, 2.5, 80)
    overtake_curves = {}
    for lead in [1, 2, 3]:
        # Symmetric lambda_A = lambda_B: waiting adds round-trip 2*kappa
        overtake_curves[str(lead)] = [
            poisson_tech_overtake_prob(1.0, 1.0, 2.0 * k, lead_jumps=lead)
            for k in kappa_vals
        ]
    # Also compute relativistic transit-lag wait vs now curves for lead=1 (v_s=0.85c)
    transit_wait = [
        preventive_war_relativistic(k, 1.0, 1.0, lead_jumps=1, v_strike=0.85)["psi_wait"]
        for k in kappa_vals
    ]
    transit_now = [
        preventive_war_relativistic(k, 1.0, 1.0, lead_jumps=1, v_strike=0.85)["psi_now"]
        for k in kappa_vals
    ]

    # Unified O(L) Relativistic Email Game examples (comparing Risk-Dominant K vs Risk-Dominant P)
    email_examples = []
    for label, pi_ret, mu_0, L_val in [
        ("Stealth Offense (pi_ret=0.05, mu_0=1e-2)", 0.05, 1e-2, 1e5),
        ("Stealth Offense (pi_ret=0.05, mu_0=1e-4)", 0.05, 1e-4, 1e5),
        ("Weak Deterrence (pi_ret=0.20, mu_0=1e-2)", 0.20, 1e-2, 1e5),
        ("Strong MAD (pi_ret=0.60, mu_0=1e-1)", 0.60, 1e-1, 1e5),
    ]:
        st = CosmicStageParams(L=L_val, g=1.0, c_s=0.2, p_k=0.98, p_sim=0.55, q_exp=0.02, pi_ret=pi_ret, r_0=0.5, phi=0.05)
        em = relativistic_email_game_analysis(mu_0=mu_0, d_ly=100.0, lambda_noise=1e-4, stage_safe=st, max_rounds=10)
        email_examples.append({
            "label": label,
            "pi_ret": pi_ret,
            "mu_0": mu_0,
            "eps": em["eps"],
            "p_B0": em["p_B0_hostile"],
            "z": em["z_posterior"],
            "asymp_rd_ratio": em["asymptotic_risk_dom_ratio"],
            "base_forces_K": em["base_forces_K"],
            "inductive_forces_K": em["inductive_forces_K"],
            "unique_K": em["unique_K_all_rounds"],
        })

    # Theorem 3.2b: Strict Axiom 1 scale-invariant d_coop*^{A1} (L -> inf)
    # Calibrated with phi_c = 0.0004/yr, phi_d = 0.0, lambda_eff = 0.002/yr, p_ret = 0.85
    lambda_tech_vals = logspace(-4.0, -1.0, 70)
    d_coop_a1_curves = {}
    max_table31_residual = 0.0
    for p0 in [0.0, 0.30, 0.60, 0.72]:
        d_coop_a1_curves[str(p0)] = [
            critical_cooperation_radius_axiom1(
                phi_c=0.0004, phi_d=0.0, lambda_eff=0.002, lambda_tech=lt, p_ret=0.85, p_0=p0
            )
            for lt in lambda_tech_vals
        ]
    for lt in [1e-4, 1e-3, 1e-2, 5e-2]:
        for p0 in [0.0, 0.30, 0.60, 0.72]:
            ds = critical_cooperation_radius_axiom1(0.0004, 0.0, 0.002, lt, 0.85, p0)
            if ds > 0.0:
                vc, vd = repeated_game_values_axiom1(ds, 0.0004, 0.0, 0.002, lt, 0.85, p0)
                max_table31_residual = max(max_table31_residual, abs(vc - vd))

    results["fig1_foundations"] = {
        "kappa_vals": kappa_vals,
        "overtake_curves": overtake_curves,
        "transit_wait": transit_wait,
        "transit_now": transit_now,
        "email_examples": email_examples,
        "lambda_tech_vals": lambda_tech_vals,
        "d_coop_a1_curves": d_coop_a1_curves,
        "max_table31_residual": max_table31_residual,
    }

    # ------------------------------------------------------------------
    # 2. Figure 2: Cosmic MAD Surface, Swordholder Cliff & Great Silence
    # ------------------------------------------------------------------
    print("[2/6] Running Cosmic MAD Deterrence, Matched 2D/3D Silence & Mask-Off...", flush=True)
    phi_grid = linspace(0.02, 0.60, 45)
    qexp_grid = linspace(0.00, 0.25, 45)
    pi_star_grid = [
        [deterrence_threshold(phi, q, p_k=0.96, r_0=0.35, g=2.0, c_s=0.5, L=1000.0) for q in qexp_grid]
        for phi in phi_grid
    ]
    sw0 = swordholder_bayesian_equilibrium(
        mu_C=0.90, pi_committed=0.95, pi_weak=0.05,
        phi=0.35, q_exp=0.02, p_k=0.96, r_0=0.35, g=2.0, c_s=0.5, L=1000.0
    )

    # Matched mean spacing ~126.0 ly:
    # 3D: rho_3d = 5.0e-7 ly^-3 -> (5e-7)^(-1/3) = 125.99 ly
    # 2D: rho_2d = 6.30e-5 ly^-2 -> (6.30e-5)^(-1/2) = 125.99 ly!
    t_elapsed_vals = linspace(0.0, 600.0, 100)
    rho_3d = 5.0e-7
    rho_2d = 6.30e-5
    silence_3d, silence_2d = {}, {}
    for xD in [0.001, 0.01, 0.05, 0.20]:
        silence_3d[str(xD)] = [
            broadcast_survival_probability(t, rho_3d, xD, nu_loc=0.85, p_k=0.95, dim=3)
            for t in t_elapsed_vals
        ]
        silence_2d[str(xD)] = [
            broadcast_survival_probability(t, rho_2d, xD, nu_loc=0.85, p_k=0.95, dim=2)
            for t in t_elapsed_vals
        ]

    # Consistent clamped Mask-Off table (x_G = 0.20, x_D = 0.10, nu_loc = 0.85, T = 400 yr)
    mask_off_table = [
        {
            "v_exp": v,
            **grabby_mask_off_threshold(
                rho_civ=5.0e-7, x_G=0.20, x_D=0.10, v_exp=v, horizon_t=400.0,
                nu_loc=0.85, resource_value_per_vol=1e-4, L=1e5, dim=3
            ),
        }
        for v in [0.10, 0.25, 0.40, 0.60]
    ]

    results["fig2_deterrence_silence"] = {
        "phi_grid": phi_grid,
        "qexp_grid": qexp_grid,
        "pi_star_grid": pi_star_grid,
        "swordholder_pi_star": sw0["pi_star"],
        "swordholder_mu_star": sw0["mu_C_star"],
        "t_elapsed_vals": t_elapsed_vals,
        "rho_3d": rho_3d,
        "rho_2d": rho_2d,
        "silence_3d": silence_3d,
        "silence_2d": silence_2d,
        "mask_off_table": mask_off_table,
    }

    # ------------------------------------------------------------------
    # 3. Figure 3: Asymptotically Converged 2D EGT Phase Atlas (24x24, t_max=2200)
    # ------------------------------------------------------------------
    print("[3/6] Computing Asymptotically Converged 2D EGT Phase Atlases (24x24, t_max=2200)...", flush=True)
    xi_grid = linspace(0.0, 0.30, 24)
    pi_grid = linspace(0.0, 0.90, 24)

    atlas_costly = sweep_egt_phase_diagram(
        xi_grid, pi_grid,
        base_params=EGTParams(q_0=0.005, phi_base=0.18, c_d=1.5, g=3.0, hunter_mode="strategic", mu=1e-4),
        t_max=2200.0,
    )
    atlas_efficient = sweep_egt_phase_diagram(
        xi_grid, pi_grid,
        base_params=EGTParams(q_0=0.005, phi_base=0.18, c_d=0.6, g=5.0, hunter_mode="strategic", mu=1e-4),
        t_max=2200.0,
    )
    results["fig3_egt_atlas"] = {
        "costly_deterrence": atlas_costly,
        "efficient_deterrence": atlas_efficient,
    }

    # ------------------------------------------------------------------
    # 4. Figure 4 & Table 6.1: Canonical Trajectories (consistent phi_base = 0.18!)
    # ------------------------------------------------------------------
    print("[4/6] Integrating All Canonical EGT Trajectories (phi_base = 0.18)...", flush=True)
    traj_configs = {
        "dark_forest": EGTParams(q_0=0.005, xi_flash=0.005, pi_ret=0.05, phi_base=0.18, c_d=1.5, g=3.0, hunter_mode="strategic", mu=1e-4),
        "quiet_forest_blind": EGTParams(q_0=0.005, xi_flash=0.25, pi_ret=0.05, phi_base=0.18, c_d=1.5, g=3.0, hunter_mode="blind", mu=1e-4),
        "flash_coexist_rat": EGTParams(q_0=0.005, xi_flash=0.25, pi_ret=0.05, phi_base=0.18, c_d=1.5, g=3.0, hunter_mode="strategic", mu=1e-4),
        "cosmic_mad": EGTParams(q_0=0.005, xi_flash=0.01, pi_ret=0.80, phi_base=0.18, c_d=1.5, g=3.0, hunter_mode="strategic", mu=1e-4),
        "rps_cycle_mu": EGTParams(q_0=0.005, xi_flash=0.01, pi_ret=0.80, phi_base=0.18, c_d=0.6, g=5.0, hunter_mode="strategic", mu=1e-4),
        "deterrent_coexist_cds": EGTParams(q_0=0.005, xi_flash=0.15, pi_ret=0.80, phi_base=0.18, c_d=0.6, g=5.0, hunter_mode="strategic", mu=1e-4),
        "berserker_blind": EGTParams(q_0=0.005, xi_flash=0.01, pi_ret=0.85, phi_base=0.18, c_d=1.5, g=3.0, hunter_mode="blind", mu=1e-4),
    }
    trajectories = {}
    for key, params in traj_configs.items():
        # Long t_max for full convergence, store zoomed display trace [0..400] for plotting + full stats
        sim_full = integrate_replicator(params, [0.25, 0.25, 0.25, 0.25], t_max=2500.0, dt=0.08, record_stride=25)
        sim_plot = integrate_replicator(params, [0.25, 0.25, 0.25, 0.25], t_max=400.0, dt=0.05, record_stride=10)
        trajectories[key] = {
            "times": sim_plot["times"],
            "traj": sim_plot["traj"],
            "attractor": sim_full["attractor"],
            "tail_mean": sim_full["tail_mean"],
            "tail_std": sim_full["tail_std"],
            "mid_amp": sim_full["mid_amp"],
            "late_amp": sim_full["late_amp"],
            "vertices": analyze_vertices(params),
            "pi_star_egt_0": egt_deterrence_threshold(params, 0.0),
        }

    # Explicit mu=0 heteroclinic cycle verification (recording consecutive C peak times & heights)
    p_het = EGTParams(q_0=0.005, xi_flash=0.01, pi_ret=0.80, phi_base=0.18, c_d=0.6, g=5.0, hunter_mode="strategic", mu=0.0)
    sim_het = integrate_replicator(p_het, [0.25, 0.25, 0.25, 0.25], t_max=2000.0, dt=0.05, record_stride=4)
    het_peaks = []
    tr_h = sim_het["traj"]
    tm_h = sim_het["times"]
    for i in range(1, len(tr_h) - 1):
        if tr_h[i][0] > tr_h[i - 1][0] and tr_h[i][0] > tr_h[i + 1][0] and tr_h[i][0] > 0.2:
            het_peaks.append({"tau": round(tm_h[i], 2), "x_C_peak": round(tr_h[i][0], 6)})
    trajectories["heteroclinic_mu0_peaks"] = het_peaks

    # Explicit tau_br QRE bounded-rationality vs. exact-rational (tau_br -> 0) sensitivity
    # on the flash-deterrence sliding manifold (Row 2b: xi=0.25, pi=0.05, phi_base=0.18)
    print("    Running tau_br sliding-manifold sensitivity sweep (0.50 -> 0.01)...", flush=True)
    tau_br_sensitivity = []
    for tau_val, mu_val, dt_val in [
        (0.50, 1e-4, 0.04),
        (0.25, 1e-4, 0.04),
        (0.25, 0.0,  0.04),
        (0.10, 1e-4, 0.02),
        (0.05, 1e-4, 0.01),
        (0.01, 1e-4, 0.004),
    ]:
        p_t = EGTParams(
            q_0=0.005, xi_flash=0.25, pi_ret=0.05, phi_base=0.18,
            c_d=1.5, g=3.0, hunter_mode="strategic", tau_br=tau_val, mu=mu_val,
        )
        stride_t = max(1, int(round(1.0 / dt_val)))
        sim_t = integrate_replicator(
            p_t, [0.25, 0.25, 0.25, 0.25], t_max=4000.0, dt=dt_val, record_stride=stride_t, early_stop=True
        )
        tau_br_sensitivity.append({
            "tau_br": tau_val,
            "mu": mu_val,
            "dt": dt_val,
            "tail_mean": sim_t["tail_mean"],
            "tail_std": sim_t["tail_std"],
            "mid_amp": sim_t["mid_amp"],
            "late_amp": sim_t["late_amp"],
            "attractor": sim_t["attractor"],
        })
    trajectories["tau_br_sensitivity"] = tau_br_sensitivity

    results["fig4_trajectories"] = trajectories

    # ------------------------------------------------------------------
    # 5. Figure 5: Strictly Causal Relativistic ABM Ensembles (N=30) + Unified Snapshot
    # ------------------------------------------------------------------
    print("[5/6] Running Strictly Causal Relativistic ABM Ensembles (N=30 each)...", flush=True)
    abm_scenarios = {
        "Dark Forest": ABMParams(xi_flash=0.01, pi_ret=0.05, commons_damage_frac=0.0005, seed=101),
        "Quiet Forest": ABMParams(xi_flash=0.65, pi_ret=0.05, commons_damage_frac=0.0005, seed=202),
        "Cosmic MAD": ABMParams(xi_flash=0.01, pi_ret=0.85, commons_damage_frac=0.0005, seed=303),
        "Grabby Hegemony": ABMParams(
            xi_flash=0.03, pi_ret=0.70, commons_damage_frac=0.0005,
            init_mix=(0.22, 0.25, 0.25, 0.22, 0.06), grab_tech_lead=3, seed=404
        ),
        "Weaponized Commons": ABMParams(xi_flash=0.02, pi_ret=0.05, commons_damage_frac=0.007, seed=505),
    }

    abm_summary = {}
    for name, params in abm_scenarios.items():
        ens = run_abm_ensemble(params, n_runs=30)
        abm_summary[name] = ens
        print(
            f"    {name:20s}: alive={ens['avg_alive_end']:5.1f}, M={ens['avg_final_M_fraction']:.2f}, "
            f"open={100*ens['avg_open_broadcaster_frac']:4.1f}%, allEM={100*ens['avg_total_em_visible_frac']:4.1f}%, "
            f"scarc_k={ens['avg_scarcity_kills']:4.1f}, ret_k={ens['avg_ret_kills']:3.1f}, checks={ens['total_causality_checks']}",
            flush=True,
        )

    # Unified snapshot from the EXACT run_relativistic_abm engine!
    snap_p = ABMParams(
        n_initial=50, t_max=1400.0, xi_flash=0.03, pi_ret=0.75,
        init_mix=(0.22, 0.25, 0.23, 0.24, 0.06), grab_tech_lead=3,
        commons_damage_frac=0.0005, seed=706,
    )
    snap_run = run_relativistic_abm(snap_p, return_snapshot=True)
    results["fig5_abm"] = {
        "ensembles": abm_summary,
        "snapshot": snap_run["snapshot"],
    }

    # ------------------------------------------------------------------
    # 6. Figure 6: Unified-Birth-Law Commons + True mu=0 Post-Scarcity Bistability (c_C = 0.4)
    # ------------------------------------------------------------------
    print("[6/6] Computing Unified Commons ODE & True Post-Scarcity Bistability Basin (c_C=0.4, mu=0, t=2500)...", flush=True)
    cp = CommonsParams()
    commons_data = {
        mode: simulate_weaponized_commons(cp, mode=mode, t_max=250.0, dt=0.5)
        for mode in ["uncoordinated_strikes", "cooperative_restraint", "intensive_escape"]
    }

    # True permanent bistability at mu=0 with modest beacon upkeep c_C = 0.4 (exact edge saddle x_C* = 0.4/2.7 = 14.81%)
    # 1. Exact continuous 2D separatrix area integral (eliminates zero-measure x_D=0 boundary bias!)
    p_bist = EGTParams(q_0=0.01, xi_flash=0.02, pi_ret=0.05, phi_base=0.002, c_C=0.4, hunter_mode="blind", mu=0.0)
    sep_res = compute_bistability_separatrix_area(p_bist, n_xd_slices=120, bisect_tol=1e-5, t_max=3500.0, dt=0.12)

    # 2. Equal-area interior cell-midpoint grid (50x50, cell centers at (i + 0.5)/50 -> ZERO points on x_D=0 boundary!)
    n_hyst = 50
    cell_h = 1.0 / n_hyst
    xc_grid = [(i + 0.5) * cell_h for i in range(n_hyst)]
    xd_grid = [(j + 0.5) * cell_h for j in range(n_hyst)]
    bist_final_C = []
    for xd in xd_grid:
        row = []
        for xc in xc_grid:
            xh = 1.0 - xc - xd
            if xh <= 1e-9:
                row.append(-1.0)
            else:
                sim = integrate_replicator(p_bist, [xc, xh, xd, 0.0], t_max=2500.0, dt=0.12, record_stride=250, early_stop=True)
                row.append(sim["final"][0])
        bist_final_C.append(row)

    results["fig6_commons_hysteresis"] = {
        "commons": commons_data,
        "c_C": 0.4,
        "edge_saddle_xC": sep_res["edge_saddle_xC"],
        "separatrix_xd_max": sep_res["xd_max"],
        "separatrix_xd": sep_res["sep_xd"],
        "separatrix_xc": sep_res["sep_xc"],
        "open_area_frac_2d": sep_res["open_area_frac"],
        "silent_area_frac_2d": sep_res["silent_area_frac"],
        "xc_grid": xc_grid,
        "xd_grid": xd_grid,
        "bist_final_C": bist_final_C,
    }

    out_path = out_dir / "thesis_results.json"
    with open(out_path, "w", encoding="utf-8") as f:
        json.dump(results, f, indent=2)

    elapsed = time.time() - t0
    print(f"\nAll experiments complete in {elapsed:.1f}s -> saved to {out_path}", flush=True)


if __name__ == "__main__":
    main()
