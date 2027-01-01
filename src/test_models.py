"""
Comprehensive Automated Verification & Regression Test Suite
============================================================
Verifies every theorem, conservation law, causality invariant, and dynamical
property across Chapters 1–8 (16 automated unit tests):
  1. Lemma 1.2 exact exponential scarcity collision bounds & root.
  2. Proposition 2.1 consistent retaliation in (K, P) and (K, K) (Q_KK >= Q_KP).
  3. Theorem 2.1 unified O(L) Relativistic Email Game: Risk-Dominant K collapses,
     Risk-Dominant P (strong MAD) escapes at L = 1e6, and Table 2.1 Row 4 exact
     booleans (base_forces_K = True, inductive_forces_K = False).
  4. Theorem 2.2 Skellam monotonicity (symmetric), decay to 0 (lambda_A > lambda_B),
     and relativistic strike-transit blind-window evaluation.
  5. Theorem 3.2a (finite) and Theorem 3.2b (strict Axiom 1, L -> inf) exact
     closed-form verification across ALL 16 Table 3.1 cells (including p0 = 0.72,
     < 1e-12 residual) plus clamping check at p0 = 0.85 -> 0.0.
  6. Theorem 4.1 stage deterrence indifference and Swordholder cliff.
  7. Theorems 5.1 & 5.2 Weibull exposure scaling & clamped consistent Mask-Off.
  8. Chapter 6 exact EGT deterrence threshold (0.1680 independent of g) &
     symmetric payoff-consistent Hunter best response.
  9. Maynard Smith 1st- and 2nd-order ESS classification (rejects H at c_C = 0,
     accepts both C and H at c_C = 0.4).
 10. Chapter 6 Hopf bifurcation & honest 3-strategy C+D+S labeling.
 11. Theorem 8.3 contrast: c_C = 0 edge instability vs. c_C = 0.4 permanent
     mu = 0 bistability.
 12. Chapter 7 ABM strict impact-time locality, dual EM visibility (C+S+G >= C+G),
     binding Axiom 2 scarcity in Cosmic MAD, and unified snapshot parity.
 13. Chapter 7 unified-birth-law Commons monotonicity across all three modes.
 14. Chapter 6 RK4 step-size convergence (dt = 0.12 vs. 0.04 at tau_br = 0.25).
 15. Chapter 6 sliding-manifold QRE temperature sensitivity (bounded-rational
     tau_br = 0.25 Hider dominance vs. near-rational tau_br = 0.01 Cooperator flip).
 16. Theorem 8.3 exact continuous 2D simplex separatrix area (~3.61% Open Coop,
     confirming zero-measure x_D = 0 boundary grid bias is eliminated).
"""

from __future__ import annotations

import math
import unittest

from cosmic_abm import ABMParams, CommonsParams, run_relativistic_abm, simulate_weaponized_commons
from evolutionary_dynamics import (
    EGTParams,
    analyze_vertices,
    build_state_payoff_matrix,
    compute_bistability_separatrix_area,
    egt_deterrence_threshold,
    integrate_replicator,
)
from game_solvers import (
    CosmicStageParams,
    broadcast_survival_probability,
    classify_stage_equilibria,
    critical_cooperation_radius_axiom1,
    critical_cooperation_radius_finite,
    deterrence_threshold,
    grabby_mask_off_threshold,
    poisson_tech_overtake_prob,
    preventive_war_relativistic,
    relativistic_email_game_analysis,
    repeated_game_values_axiom1,
    repeated_game_values_finite,
    scarcity_collision_horizon,
    stage_payoffs,
    swordholder_bayesian_equilibrium,
)


class TestCosmicSociology(unittest.TestCase):
    def test_01_lemma_1_2_scarcity_horizon(self) -> None:
        res = scarcity_collision_horizon(1e12, [1.0, 2.0, 0.5], [0.01, 0.012, 0.008])
        self.assertGreaterEqual(res["t_star"], res["t_lower"] - 1e-9)
        self.assertLessEqual(res["t_star"], res["t_upper"] + 1e-9)
        self.assertLess(res["residual"], 1e-1)
        res_eq = scarcity_collision_horizon(1000.0, [2.0, 3.0], [0.05, 0.05])
        self.assertAlmostEqual(res_eq["t_star"], math.log(200.0) / 0.05, places=10)

    def test_02_prop_2_1_consistent_KK_retaliation(self) -> None:
        # Even when pi_ret = 0.85 > p_sim = 0.55, Q_KK must be >= Q_KP!
        p = CosmicStageParams(L=1e4, p_k=0.98, p_sim=0.55, q_exp=0.02, pi_ret=0.85, r_0=0.5, phi=0.15)
        u = stage_payoffs(p)
        self.assertGreaterEqual(u["Q_KK"], u["Q_KP"])
        # Strict dominance when phi > Q_KP
        p_df = CosmicStageParams(L=1e5, p_k=0.98, p_sim=0.55, q_exp=0.01, pi_ret=0.0, r_0=0.5, phi=0.15)
        eq = classify_stage_equilibria(p_df)
        self.assertEqual(eq["regime"], "Dark Forest (Strict Dominance of K)")

    def test_03_theorem_2_1_unified_risk_dominant_email_game(self) -> None:
        # Risk-dominant (K, K) collapses uniquely at L = 1e6
        p_rdK = CosmicStageParams(L=1e6, g=1.0, c_s=0.2, p_k=0.98, p_sim=0.55, q_exp=0.02, pi_ret=0.10, r_0=0.5, phi=0.05)
        em_k = relativistic_email_game_analysis(0.05, 100.0, 1e-4, p_rdK, max_rounds=20)
        self.assertTrue(em_k["unique_K_all_rounds"])
        self.assertLess(em_k["asymptotic_risk_dom_ratio"], 1.0)
        # Risk-dominant (P, P) under strong MAD does NOT collapse even at L = 1e6!
        p_rdP = CosmicStageParams(L=1e6, g=1.0, c_s=0.2, p_k=0.98, p_sim=0.55, q_exp=0.02, pi_ret=0.60, r_0=0.5, phi=0.05)
        em_p = relativistic_email_game_analysis(0.05, 100.0, 1e-4, p_rdP, max_rounds=20)
        self.assertFalse(em_p["unique_K_all_rounds"])
        self.assertGreater(em_p["asymptotic_risk_dom_ratio"], 1.0)
        # Exact Table 2.1 Row 4 check (pi_ret=0.60, mu_0=0.10, L=1e5):
        # Condition 1 (Base Forces K) IS True (p_B0/(1-p_B0)=11.17 > 3.59),
        # while Condition 2 (Inductive Forces K) is False -> MAD escapes collapse!
        p_row4 = CosmicStageParams(L=1e5, g=1.0, c_s=0.2, p_k=0.98, p_sim=0.55, q_exp=0.02, pi_ret=0.60, r_0=0.5, phi=0.05)
        em_r4 = relativistic_email_game_analysis(0.10, 100.0, 1e-4, p_row4, max_rounds=10)
        self.assertTrue(em_r4["base_forces_K"])
        self.assertFalse(em_r4["inductive_forces_K"])
        self.assertFalse(em_r4["unique_K_all_rounds"])

    def test_04_theorem_2_2_skellam_and_relativistic_transit_lag(self) -> None:
        # Symmetric rates: strictly increasing with delta_t toward 0.5
        p1 = poisson_tech_overtake_prob(0.01, 0.01, 10.0, lead_jumps=1)
        p2 = poisson_tech_overtake_prob(0.01, 0.01, 100.0, lead_jumps=1)
        p3 = poisson_tech_overtake_prob(0.01, 0.01, 500.0, lead_jumps=1)
        self.assertLess(p1, p2)
        self.assertLess(p2, p3)
        # Asymmetric faster leader (lambda_A > lambda_B): decays toward 0 at large delta_t!
        p_asym_short = poisson_tech_overtake_prob(0.02, 0.01, 100.0, lead_jumps=1)
        p_asym_long = poisson_tech_overtake_prob(0.02, 0.01, 2000.0, lead_jumps=1)
        self.assertLess(p_asym_long, p_asym_short)
        self.assertLess(p_asym_long, 0.01)
        # Relativistic transit lag: tau_wait = tau_now + 2*d/c
        pw = preventive_war_relativistic(d_ly=100.0, lambda_A=0.004, lambda_B=0.004, lead_jumps=1, v_strike=0.85)
        self.assertAlmostEqual(pw["tau_wait"] - pw["tau_now"], 200.0, places=9)
        self.assertGreater(pw["psi_wait"], pw["psi_now"])

    def test_05_theorem_3_2_finite_and_axiom1_table_exact(self) -> None:
        # Verify ALL 16 Table 3.1 cells (Theorem 3.2b strict Axiom 1, L -> inf),
        # including exact column 4 (p0 = 0.72), AND confirm p0 = 0.85 clamps to 0.0!
        for lt in [1e-4, 1e-3, 1e-2, 5e-2]:
            for p0 in [0.0, 0.30, 0.60, 0.72]:
                d_a1 = critical_cooperation_radius_axiom1(0.0004, 0.0, 0.002, lt, 0.85, p0)
                self.assertGreater(d_a1, 0.0)
                vc, vd = repeated_game_values_axiom1(d_a1, 0.0004, 0.0, 0.002, lt, 0.85, p0)
                self.assertLess(abs(vc - vd), 1e-12)
                vc_in, vd_in = repeated_game_values_axiom1(d_a1 * 0.99, 0.0004, 0.0, 0.002, lt, 0.85, p0)
                self.assertGreater(vc_in, vd_in)
                vc_out, vd_out = repeated_game_values_axiom1(d_a1 * 1.01, 0.0004, 0.0, 0.002, lt, 0.85, p0)
                self.assertLess(vc_out, vd_out)
            self.assertEqual(critical_cooperation_radius_axiom1(0.0004, 0.0, 0.002, lt, 0.85, 0.85), 0.0)
        # Also verify Theorem 3.2a (finite L_pun = 5000)
        d_fin = critical_cooperation_radius_finite(1.0, 2.5, 0.002, 1e-3, 5000.0, 0.30)
        vc_f, vd_f = repeated_game_values_finite(d_fin, 1.0, 2.5, 0.002, 1e-3, 5000.0, 0.30)
        self.assertLess(abs(vc_f - vd_f), 1e-11)

    def test_06_theorem_4_1_deterrence_and_swordholder(self) -> None:
        phi, q_exp, p_k, r_0, g, c_s, L = 0.35, 0.02, 0.96, 0.35, 2.0, 0.5, 1000.0
        pi_star = deterrence_threshold(phi, q_exp, p_k, r_0, g, c_s, L)
        u = stage_payoffs(CosmicStageParams(L=L, g=g, c_s=c_s, p_k=p_k, q_exp=q_exp, pi_ret=pi_star, r_0=r_0, phi=phi))
        self.assertAlmostEqual(u["u_KP"], u["u_PP"], places=9)
        sw = swordholder_bayesian_equilibrium(0.90, 0.95, 0.05, phi, q_exp, p_k, r_0, g, c_s, L)
        self.assertTrue(sw["deterred"])
        self.assertAlmostEqual(sw["pi_star"], 0.3247, places=3)

    def test_07_theorems_5_1_and_5_2_clamped_consistent(self) -> None:
        # 2D density for 126 ly mean spacing = 1 / 126^2 = 6.299e-5
        s3 = broadcast_survival_probability(600.0, 5e-7, 0.01, 0.85, 0.95, dim=3)
        s2 = broadcast_survival_probability(600.0, 6.30e-5, 0.01, 0.85, 0.95, dim=2)
        self.assertLess(s3, s2)
        # Mask-Off must NOT throw on high v_exp (clamped cleanly to [0, 1])
        for v_exp in [0.10, 0.25, 0.50, 0.75]:
            mo = grabby_mask_off_threshold(5e-7, x_G=0.20, x_D=0.10, v_exp=v_exp, horizon_t=400.0, nu_loc=0.85, resource_value_per_vol=1e-4, L=1e5)
            self.assertGreaterEqual(mo["max_tolerable_enemy_pk"], 0.0)
            self.assertLessEqual(mo["max_tolerable_enemy_pk"], 1.0)
        # Must reject inconsistent x_G + x_D > 1
        with self.assertRaises(AssertionError):
            grabby_mask_off_threshold(5e-7, x_G=0.95, x_D=0.10, v_exp=0.25, horizon_t=400.0, nu_loc=0.85, resource_value_per_vol=1e-4, L=1e5)

    def test_08_egt_exact_deterrence_threshold_and_rationality(self) -> None:
        # Exact EGT deterrence threshold must be 0.168025... INDEPENDENT of g!
        pA = EGTParams(g=3.0, c_d=1.5, phi_base=0.18, q_0=0.005)
        pB = EGTParams(g=5.0, c_d=0.6, phi_base=0.18, q_0=0.005)
        tA = egt_deterrence_threshold(pA, 0.0)
        tB = egt_deterrence_threshold(pB, 0.0)
        self.assertAlmostEqual(tA, tB, places=12)
        self.assertAlmostEqual(tA, 0.168025, places=5)
        # Strategic Hunter must NEVER take a strictly worse action than refraining (-phi*L)
        for xi in [0.005, 0.10, 0.25]:
            for pi in [0.05, 0.14, 0.50]:
                p = EGTParams(xi_flash=xi, pi_ret=pi, tau_br=0.0)
                for xD in [0.0, 0.25, 0.5, 1.0]:
                    A, _ = build_state_payoff_matrix(p, xD)
                    u_ref = -p.phi_base * p.L
                    self.assertGreaterEqual(A[2][0], u_ref - 1e-9)
                    self.assertGreaterEqual(A[2][1], u_ref - 1e-9)
                    self.assertGreaterEqual(A[2][3], u_ref - 1e-9)

    def test_09_maynard_smith_second_order_ess(self) -> None:
        # At phi=0.002, c_C=0: H is weak Nash but NOT ESS (C invades at 2nd order!)
        p0 = EGTParams(q_0=0.01, xi_flash=0.02, pi_ret=0.05, phi_base=0.002, c_C=0.0, hunter_mode="blind")
        v0 = analyze_vertices(p0)
        self.assertTrue(v0["H"]["is_nash"])
        self.assertFalse(v0["H"]["is_ess"])
        self.assertTrue(v0["C"]["is_ess"])
        # At phi=0.002, c_C=0.4: BOTH C and H are strict ESS!
        p4 = EGTParams(q_0=0.01, xi_flash=0.02, pi_ret=0.05, phi_base=0.002, c_C=0.4, hunter_mode="blind")
        v4 = analyze_vertices(p4)
        self.assertTrue(v4["H"]["is_ess"])
        self.assertTrue(v4["C"]["is_ess"])

    def test_10_hopf_and_honest_3_strategy_CDS_label(self) -> None:
        p_cyc = EGTParams(xi_flash=0.01, pi_ret=0.80, phi_base=0.18, c_d=0.6, g=5.0, mu=1e-4)
        s_cyc = integrate_replicator(p_cyc, [0.25, 0.25, 0.25, 0.25], t_max=1600.0)
        self.assertEqual(s_cyc["attractor"], "Cyclic Era (S->C->D->S)")

        p_static = EGTParams(xi_flash=0.15, pi_ret=0.80, phi_base=0.18, c_d=0.6, g=5.0, mu=1e-4)
        s_st = integrate_replicator(p_static, [0.25, 0.25, 0.25, 0.25], t_max=1600.0)
        self.assertEqual(s_st["attractor"], "Deterrent Coexistence (C+D+S)")
        self.assertGreater(s_st["tail_mean"][2], 0.01)  # Residual Hunters honestly accounted for

    def test_11_theorem_8_3_true_bistability_vs_zero_cost(self) -> None:
        # c_C = 0: [0.01, 0.99, 0, 0] invades H -> C = 100%
        p0 = EGTParams(q_0=0.01, xi_flash=0.02, pi_ret=0.05, phi_base=0.002, c_C=0.0, hunter_mode="blind", mu=0.0)
        s0 = integrate_replicator(p0, [0.01, 0.99, 0.0, 0.0], t_max=4000.0, dt=0.08, record_stride=200)
        self.assertGreater(s0["final"][0], 0.99)
        # c_C = 0.4: [0.50, 0.45, 0.05, 0] is permanently trapped at H = 100% even at t=4000, mu=0!
        p4 = EGTParams(q_0=0.01, xi_flash=0.02, pi_ret=0.05, phi_base=0.002, c_C=0.4, hunter_mode="blind", mu=0.0)
        s4_trap = integrate_replicator(p4, [0.50, 0.45, 0.05, 0.0], t_max=4000.0, dt=0.08, record_stride=200)
        self.assertGreater(s4_trap["final"][1], 0.999)
        # While [0.80, 0.18, 0.02, 0] recovers C = 100%!
        s4_rec = integrate_replicator(p4, [0.80, 0.18, 0.02, 0.0], t_max=4000.0, dt=0.08, record_stride=200)
        self.assertGreater(s4_rec["final"][0], 0.999)

    def test_12_abm_impact_locality_scarcity_and_visibility(self) -> None:
        # Cosmic MAD: verify impact-time M depletion, binding scarcity, dual visibility, snapshot parity
        p = ABMParams(xi_flash=0.01, pi_ret=0.85, commons_damage_frac=0.0005, seed=303)
        r1 = run_relativistic_abm(p, return_snapshot=False)
        r2 = run_relativistic_abm(p, return_snapshot=True)
        self.assertEqual(r1["total_strikes"], r2["total_strikes"])
        self.assertEqual(r1["total_alive_end"], r2["total_alive_end"])
        self.assertEqual(r1["causality_checks_passed"], r2["snapshot"]["causality_checks"])
        self.assertGreaterEqual(r1["final_total_em_visible_frac"], r1["final_open_broadcaster_frac"])
        # Verify M_current matches exact impact count (never launch count!)
        expected_M_frac = max(0.0, 1.0 - r1["total_strikes_impacted"] * p.commons_damage_frac)
        self.assertAlmostEqual(r1["final_M_fraction"], expected_M_frac, places=10)
        # Verify Axiom 2 scarcity genuinely binds in Cosmic MAD!
        self.assertGreater(r1["kills_scarcity"], 0)

    def test_13_unified_commons_birth_law(self) -> None:
        cp = CommonsParams()
        u_str = simulate_weaponized_commons(cp, mode="uncoordinated_strikes")
        u_coop = simulate_weaponized_commons(cp, mode="cooperative_restraint")
        u_int = simulate_weaponized_commons(cp, mode="intensive_escape")
        self.assertLess(u_str["M"][-1], u_coop["M"][-1])
        self.assertLess(u_str["N"][-1], u_coop["N"][-1])
        self.assertLess(u_coop["N"][-1], u_int["N"][-1])

    def test_14_rk4_step_size_convergence(self) -> None:
        p = EGTParams(xi_flash=0.18, pi_ret=0.50, phi_base=0.18, c_d=1.5, g=3.0, mu=1e-4)
        s_coarse = integrate_replicator(p, [0.25, 0.25, 0.25, 0.25], t_max=1500.0, dt=0.12, record_stride=25, early_stop=True)
        s_fine = integrate_replicator(p, [0.25, 0.25, 0.25, 0.25], t_max=1500.0, dt=0.04, record_stride=75)
        self.assertEqual(s_coarse["attractor"], s_fine["attractor"])
        for a, b in zip(s_coarse["tail_mean"], s_fine["tail_mean"]):
            self.assertAlmostEqual(a, b, delta=1e-3)

    def test_15_tau_br_sliding_manifold_sensitivity(self) -> None:
        # On the flash-deterrence sliding manifold (xi=0.25, pi=0.05), bounded-rational
        # QRE (tau_br=0.25) is Hider-dominated, whereas sharp near-rational (tau_br=0.01)
        # flips sharply to Cooperator-dominated (C > 0.55 > H)!
        p_qre = EGTParams(xi_flash=0.25, pi_ret=0.05, phi_base=0.18, c_d=1.5, g=3.0, tau_br=0.25, mu=1e-4)
        s_qre = integrate_replicator(p_qre, [0.25, 0.25, 0.25, 0.25], t_max=3000.0, dt=0.04, record_stride=25)
        self.assertGreater(s_qre["tail_mean"][1], 0.80)
        self.assertLess(s_qre["tail_mean"][0], 0.05)

        p_rat = EGTParams(xi_flash=0.25, pi_ret=0.05, phi_base=0.18, c_d=1.5, g=3.0, tau_br=0.01, mu=1e-4)
        s_rat = integrate_replicator(p_rat, [0.25, 0.25, 0.25, 0.25], t_max=3000.0, dt=0.004, record_stride=250)
        self.assertGreater(s_rat["tail_mean"][0], 0.55)
        self.assertGreater(s_rat["tail_mean"][0], s_rat["tail_mean"][1])

    def test_16_bistability_continuous_2d_area_no_boundary_bias(self) -> None:
        p_bist = EGTParams(q_0=0.01, xi_flash=0.02, pi_ret=0.05, phi_base=0.002, c_C=0.4, hunter_mode="blind", mu=0.0)
        sep = compute_bistability_separatrix_area(p_bist, n_xd_slices=40, bisect_tol=1e-4, t_max=2500.0, dt=0.12)
        self.assertAlmostEqual(sep["edge_saddle_xC"], 0.4 / 2.7, places=9)
        # True continuous 2D simplex open area is ~3.61% (NOT 6.5% boundary-biased grid!)
        self.assertGreater(sep["open_area_frac"], 0.032)
        self.assertLess(sep["open_area_frac"], 0.040)


if __name__ == "__main__":
    unittest.main(verbosity=2)
