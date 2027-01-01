"""
Extract exact summary tables and verification statistics from data/thesis_results.json
"""

from __future__ import annotations

import json
from collections import Counter
from pathlib import Path

from game_solvers import (
    critical_cooperation_radius_axiom1,
    critical_cooperation_radius_finite,
    scarcity_collision_horizon,
)


def main() -> None:
    data_path = Path(__file__).resolve().parent.parent / "data" / "thesis_results.json"
    with open(data_path, "r", encoding="utf-8") as f:
        d = json.load(f)

    print("=== 1. LEMMA 1.2 SCARCITY HORIZON (EXACT EXPONENTIAL) ===")
    for label, M, R0s, gs in [
        ("Slow (0.1%)", 1e12, [1.0, 2.0, 0.5], [0.001, 0.0015, 0.0008]),
        ("Baseline (1%)", 1e12, [1.0, 2.0, 0.5], [0.01, 0.012, 0.008]),
        ("Rapid (2%)", 1e12, [1.0, 2.0, 0.5], [0.02, 0.015, 0.025]),
    ]:
        h = scarcity_collision_horizon(M, R0s, gs)
        print(f"  {label:14s}: t*={h['t_star']:.2f}, bounds=[{h['t_lower']:.2f}, {h['t_upper']:.2f}]")

    print("\n=== 2. THEOREM 2.1 UNIFIED O(L) RELATIVISTIC EMAIL GAME ===")
    for row in d["fig1_foundations"]["email_examples"]:
        print(
            f"  {row['label']:42s} | p_B0={row['p_B0']:.4f} | z={row['z']:.6f} | "
            f"RD_ratio={row['asymp_rd_ratio']:.4f} | base_K={row['base_forces_K']} | "
            f"ind_K={row['inductive_forces_K']} | unique_K={row['unique_K']}"
        )

    print("\n=== 3. THEOREM 3.2b STRICT AXIOM 1 d_coop*^{A1} (L -> inf) ===")
    print(f"  Verified max |V_C/L - V_dev/L| across Table 3.1 = {d['fig1_foundations']['max_table31_residual']:.2e}")
    for lt in [1e-4, 1e-3, 1e-2, 5e-2]:
        vals = [
            f"p0={p0}: {critical_cooperation_radius_axiom1(0.0004, 0.0, 0.002, lt, 0.85, p0):.2f} ly"
            for p0 in [0.0, 0.30, 0.60, 0.72]
        ]
        print(f"  lambda_tech={lt:.0e} -> " + " | ".join(vals))

    print("\n=== 4. THEOREM 4.1 SWORDHOLDER CLIFF ===")
    f2 = d["fig2_deterrence_silence"]
    print(f"  Swordholder (phi=0.35, q_exp=0.02, g=2.0, c_s=0.5, L=1000): pi_ret*={f2['swordholder_pi_star']:.4f}, mu_C*={f2['swordholder_mu_star']:.4f}")

    print("\n=== 5. THEOREMS 5.1 & 5.2 GREAT SILENCE (126 ly matched 2D/3D) & MASK-OFF ===")
    ts = f2["t_elapsed_vals"]
    for target_t in [97, 303, 600]:
        idx = min(range(len(ts)), key=lambda i: abs(ts[i] - target_t))
        s3 = ", ".join(f"xD={k}:{100*f2['silence_3d'][k][idx]:.2f}%" for k in ["0.001", "0.01", "0.05", "0.2"])
        s2 = ", ".join(f"xD={k}:{100*f2['silence_2d'][k][idx]:.2f}%" for k in ["0.001", "0.01", "0.05", "0.2"])
        print(f"  t={ts[idx]:5.1f} yr | 3D: {s3}")
        print(f"             | 2D: {s2}")
    for mo in f2["mask_off_table"]:
        print(f"  Mask-Off v={mo['v_exp']:.2f}c (xG={mo['x_G']}, xD={mo['x_D']}): p_engulf={100*mo['p_engulfed_if_hiding']:.2f}%, budget={mo['risk_budget']:.4f}, p_k_max={mo['max_tolerable_enemy_pk']:.4f}, req_def={100*mo['required_defense_dominance']:.2f}%")

    print("\n=== 6. CHAPTER 6 EGT TRAJECTORIES & ASYMPTOTIC PHASE ATLAS COUNTS ===")
    f4 = d["fig4_trajectories"]
    for key in ["dark_forest", "quiet_forest_blind", "flash_coexist_rat", "cosmic_mad", "rps_cycle_mu", "deterrent_coexist_cds", "berserker_blind"]:
        tr = f4[key]
        tm = [round(v, 4) for v in tr["tail_mean"]]
        ts_std = [round(v, 4) for v in tr["tail_std"]]
        ess = [k for k, v in tr["vertices"].items() if v["is_ess"]]
        print(f"  {key:22s}: {tr['attractor']:30s} | ESS={str(ess):6s} | mean={tm} | std={ts_std} | amp={tr['late_amp']:.4f}")
    print(f"  Heteroclinic mu=0 C-peaks: {f4['heteroclinic_mu0_peaks']}")
    print("  Sliding-Manifold tau_br Sensitivity (xi=0.25, pi=0.05, phi=0.18, t_max=4000):")
    for row in f4["tau_br_sensitivity"]:
        tm = [round(100.0 * v, 2) for v in row["tail_mean"]]
        print(
            f"    tau_br={row['tau_br']:4.2f}, mu={row['mu']:.0e} (dt={row['dt']:.3f}): "
            f"[C,H,D,S]%={tm} | mid_amp={row['mid_amp']:.4f}, late_amp={row['late_amp']:.4f} | {row['attractor']}"
        )

    for panel_name in ["costly_deterrence", "efficient_deterrence"]:
        pa = d["fig3_egt_atlas"][panel_name]
        cnt = Counter(c for row in pa["regimes"] for c in row)
        tot = sum(cnt.values())
        print(f"  Phase Atlas [{panel_name}] (pi_star_egt(0)={pa['pi_star_xD0']:.4f}, {tot} cells):")
        for k, v in cnt.most_common():
            print(f"    - {k:32s}: {v:3d} ({100*v/tot:.1f}%)")

    print("\n=== 7. CHAPTER 7 RELATIVISTIC ABM ENSEMBLES (N=30, IMPACT-LOCAL) ===")
    total_checks = 0
    for name, ens in d["fig5_abm"]["ensembles"].items():
        total_checks += ens["total_causality_checks"]
        sm, se = ens["surv_mean"], ens["surv_se"]
        s_str = ", ".join(f"{s}:{100*sm[s]:.1f}+/-{100*se[s]:.1f}%" for s in ["C", "H", "D", "S", "G"])
        print(
            f"  {name:20s}: alive={ens['avg_alive_end']:5.2f}, life={ens['avg_lifespan']:6.1f}yr, "
            f"M={ens['avg_final_M_fraction']:.3f}, open(C+G)={100*ens['avg_open_broadcaster_frac']:4.1f}%, "
            f"allEM(C+S+G)={100*ens['avg_total_em_visible_frac']:4.1f}%, strikes={ens['avg_strikes']:5.1f}, "
            f"scarc_k={ens['avg_scarcity_kills']:4.1f}, ret_k={ens['avg_ret_kills']:3.1f}"
        )
        print(f"      surv: {s_str}")
    print(f"  TOTAL CAUSALITY CHECKS PASSED: {total_checks:,} (snapshot checks: {d['fig5_abm']['snapshot']['causality_checks']:,})")

    print("\n=== 8. UNIFIED COMMONS ODE & TRUE POST-SCARCITY BISTABILITY (c_C=0.4, mu=0, t=2500) ===")
    f6 = d["fig6_commons_hysteresis"]
    for mode, out in f6["commons"].items():
        print(f"  Commons [{mode:22s}]: final N={out['N'][-1]:.2f}, final M={out['M'][-1]:.1f}/{out['M'][0]:.0f}, strikes={out['cum_strikes'][-1]:.1f}")
    bgrid = f6["bist_final_C"]
    valid = sum(1 for row in bgrid for v in row if v >= 0.0)
    open_c = sum(1 for row in bgrid for v in row if v > 0.5)
    silent_h = sum(1 for row in bgrid for v in row if 0.0 <= v <= 0.5)
    print(
        f"  True Bistability (c_C={f6['c_C']}, exact edge saddle x_C*={100*f6['edge_saddle_xC']:.2f}%, x_D_max={100*f6['separatrix_xd_max']:.2f}%):"
    )
    print(
        f"    Exact 2D Continuous Simplex Integral : {100*f6['open_area_frac_2d']:.2f}% Open Coop | {100*f6['silent_area_frac_2d']:.2f}% Permanent Silence Trap!"
    )
    print(
        f"    Equal-Area Interior Midpoint Grid    : {open_c}/{valid} ({100*open_c/valid:.2f}%) Open Coop | {silent_h}/{valid} ({100*silent_h/valid:.2f}%) Permanent Silence Trap!"
    )


if __name__ == "__main__":
    main()
