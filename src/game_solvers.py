"""
Core Game-Theoretic Solvers for Cosmic Sociology
================================================
Implements exact analytical and numerical solvers for:
1. Axiom 1 & 2 primitives: Separable catastrophe utility u = W - (1 - S) * L
   and exact exponential Scarcity Collision Horizon t* (Lemma 1.2).
2. Symmetric Cosmic Stage Game with consistent retaliation accounting in both
   (K, P) and (K, K) (Proposition 2.1).
3. Relativistic Electronic Mail Game unified with exact Section 2.1 O(L)
   mortality payoffs and Risk-Dominance Collapse criterion (Theorem 2.1).
4. Technological Singularity Commitment Problem with exact Skellam/Bessel
   monotonicity and relativistic strike-transit lag (Theorem 2.2).
5. Relativistic Repeated Game: both Finite-Punishment (Theorem 3.2a) and
   Strict Axiom 1 Survival-Scaled (Theorem 3.2b, L -> inf) Critical
   Cooperation Radius d_coop*.
6. Cosmic MAD Deterrence & Incomplete-Information Swordholder Game (Theorem 4.1).
7. Great Silence Weibull Exposure Law (Theorem 5.1) & Consistent Clamped
   Grabby Mask-Off Threshold with explicit Grabby share x_G (Theorem 5.2).
"""

from __future__ import annotations

import math
from dataclasses import dataclass
from typing import Dict, List, Tuple


# ---------------------------------------------------------------------------
# 1. Axiomatic Primitives (Axioms 1 & 2, Lemma 1.2)
# ---------------------------------------------------------------------------

def scarcity_collision_horizon(
    m_total: float,
    initial_demands: List[float],
    growth_rates: List[float],
    tol: float = 1e-13,
    max_iter: int = 200,
) -> Dict[str, float]:
    """
    Solve sum_i R_i(0) * exp(g_i * t*) = M_total for exact collision horizon t*
    under exact exponential demand R_i'(t) = g_i * R_i(t), returning both exact
    root and Lemma 1.2 lower/upper bounds.
    """
    assert len(initial_demands) == len(growth_rates) and len(initial_demands) >= 1
    assert all(r > 0 for r in initial_demands)
    assert all(g > 0 for g in growth_rates)
    r_sum = sum(initial_demands)
    if r_sum >= m_total:
        return {
            "t_star": 0.0,
            "t_lower": 0.0,
            "t_upper": 0.0,
            "residual": r_sum - m_total,
        }

    g_min = min(growth_rates)
    g_max = max(growth_rates)
    t_lower = math.log(m_total / r_sum) / g_max
    t_upper = math.log(m_total / r_sum) / g_min

    def f(t: float) -> float:
        return sum(r * math.exp(g * t) for r, g in zip(initial_demands, growth_rates)) - m_total

    def df(t: float) -> float:
        return sum(r * g * math.exp(g * t) for r, g in zip(initial_demands, growth_rates))

    lo, hi = t_lower, t_upper
    t = 0.5 * (lo + hi)
    for _ in range(max_iter):
        val = f(t)
        if abs(val) <= tol * m_total:
            break
        if val < 0:
            lo = t
        else:
            hi = t
        deriv = df(t)
        t_new = t - val / deriv if deriv > 0 else 0.5 * (lo + hi)
        if not (lo < t_new < hi):
            t_new = 0.5 * (lo + hi)
        if abs(t_new - t) <= tol:
            t = t_new
            break
        t = t_new

    return {
        "t_star": t,
        "t_lower": t_lower,
        "t_upper": t_upper,
        "residual": abs(f(t)),
    }


# ---------------------------------------------------------------------------
# 2. Cosmic Security Dilemma & Preemption Stage Game (Proposition 2.1)
# ---------------------------------------------------------------------------

@dataclass
class CosmicStageParams:
    L: float = 1000.0        # Catastrophic extinction penalty (separable u = W - (1-S)*L)
    g: float = 1.0           # Peaceful cooperation surplus
    c_s: float = 0.2         # Upfront preemptive strike cost
    p_k: float = 0.98        # First-strike kill probability (offense dominance)
    p_sim: float = 0.55      # Incoming direct kill prob under simultaneous strike (p_sim < p_k)
    q_exp: float = 0.02      # Third-party exposure mortality prob when striking
    pi_ret: float = 0.0      # Target automated dead-man's switch retaliation prob
    r_0: float = 0.50        # Retaliation prob if unilateral first strike misses
    phi: float = 0.15        # Future Axiom 2 / tech-leap mortality hazard under (P, P)


def stage_payoffs(p: CosmicStageParams) -> Dict[str, float]:
    """
    Exact survival-probability-consistent payoffs for symmetric 2-player game
    with actions {P (Peace), K (Strike)} under u(S, W; L) = W - (1 - S) * L.

    Dead-man's switch pi_ret is consistently included in BOTH (K, P) and (K, K),
    guaranteeing Q_1(K, K) >= Q_1(K, P) whenever p_sim >= (1 - p_k) * r_0.
    """
    # (P, P): receive cooperative gain +g, future hazard phi
    u_PP = p.g - p.phi * p.L

    # (K, P): attacker pays c_s; faces exposure, dead-man's switch, and miss-retaliation
    s_KP = (1.0 - p.q_exp) * (1.0 - p.pi_ret) * (1.0 - (1.0 - p.p_k) * p.r_0)
    q_KP = 1.0 - s_KP
    u_KP = -p.c_s - q_KP * p.L

    # (P, K): peaceful defender faces incoming first strike p_k
    u_PK = -p.p_k * p.L

    # (K, K): simultaneous launch; each faces incoming p_sim, own exposure q_exp,
    # and target's automated dead-man's switch pi_ret (independent coordinate/retaliation trigger)
    s_KK = (1.0 - p.p_sim) * (1.0 - p.q_exp) * (1.0 - p.pi_ret)
    q_KK = 1.0 - s_KK
    u_KK = -p.c_s - q_KK * p.L

    return {
        "u_PP": u_PP,
        "u_KP": u_KP,
        "u_PK": u_PK,
        "u_KK": u_KK,
        "Q_KP": q_KP,
        "Q_KK": q_KK,
    }


def classify_stage_equilibria(p: CosmicStageParams) -> Dict[str, object]:
    """
    Classify pure/mixed Nash Equilibria and Harsanyi-Selten Risk Dominance
    for the symmetric 2-player Cosmic Stage Game (Proposition 2.1).
    """
    u = stage_payoffs(p)
    u_PP, u_KP, u_PK, u_KK = u["u_PP"], u["u_KP"], u["u_PK"], u["u_KK"]

    pure_ne = []
    if u_PP >= u_KP:
        pure_ne.append(("P", "P"))
    if u_KK >= u_PK:
        pure_ne.append(("K", "K"))
    if u_KP >= u_PP and u_PK >= u_KK:
        pure_ne.append(("K", "P"))
        pure_ne.append(("P", "K"))

    denom = (u_PP - u_KP) + (u_KK - u_PK)
    p_star = None
    risk_dominant = None
    regime = "Other"

    if u_KP > u_PP and u_KK > u_PK:
        regime = "Dark Forest (Strict Dominance of K)"
        risk_dominant = ("K", "K")
        p_star = 0.0
    elif u_PP > u_KP and u_PK > u_KK:
        regime = "Peaceful Dominance (Strict Dominance of P)"
        risk_dominant = ("P", "P")
        p_star = 1.0
    elif u_PP >= u_KP and u_KK >= u_PK:
        regime = "Cosmic Stag Hunt (Coordination / Risk-Dominant Security Dilemma)"
        if abs(denom) > 1e-15:
            p_star = (u_PP - u_KP) / denom
            risk_dominant = ("K", "K") if p_star < 0.5 else ("P", "P")
    else:
        regime = "Hawk-Dove / Anti-Coordination"
        if abs(denom) > 1e-15:
            p_star = (u_PP - u_KP) / denom

    return {
        "payoffs": u,
        "pure_ne": pure_ne,
        "p_star_K": p_star,
        "risk_dominant": risk_dominant,
        "regime": regime,
        "pareto_PP_over_KK": u_PP > u_KK,
    }


# ---------------------------------------------------------------------------
# 3. Relativistic Electronic Mail Game (Theorem 2.1 — Unified O(L) Payoffs)
# ---------------------------------------------------------------------------

def relativistic_email_game_analysis(
    mu_0: float,
    d_ly: float,
    lambda_noise: float,
    stage_safe: CosmicStageParams,
    max_rounds: int = 50,
    c: float = 1.0,
) -> Dict[str, object]:
    """
    Exact Bayesian equilibrium uniqueness analysis for Rubinstein's Electronic
    Mail Game embedded in relativistic spacetime (tau = d/c,
    eps = 1 - exp(-lambda_noise * d / c)) using the ACTUAL Section 2.1 O(L)
    mortality payoffs in state omega_safe (where (P, P) and (K, K) are both NE,
    i.e., delta_peace > 0 and delta_risk > 0).

    Note: "Always play K" is always a BNE. This function evaluates the exact
    necessary and sufficient conditions for EVERY BNE (where A plays K at T_A=0)
    to collapse uniquely to Strike (K) across all finite confirmation counts m:
      - Base uniqueness (T_B = 0):   p_B0 * delta_risk > (1 - p_B0) * delta_peace
      - Inductive collapse (m >= 1): z * delta_risk > (1 - z) * delta_peace
        <=> delta_peace / delta_risk < 1 / (1 - eps).
    In the L -> inf limit, inductive collapse holds iff:
        Q_KP - phi < (p_k - Q_KK) / (1 - eps)
    (exact risk-dominance / Morris-Rob-Shin criterion!).
    """
    tau = d_ly / c
    eps = 1.0 - math.exp(-lambda_noise * tau)
    u = stage_payoffs(stage_safe)

    # Gain of K over P when rival plays K (in omega_safe):
    delta_risk = u["u_KK"] - u["u_PK"]
    # Gain of P over K when rival plays P (in omega_safe):
    delta_peace = u["u_PP"] - u["u_KP"]

    if eps <= 0.0:
        return {
            "tau": 0.0,
            "eps": 0.0,
            "unique_K_all_rounds": False,
            "reason": "Zero latency/noise allows common knowledge.",
        }

    # If K already strictly dominates P in omega_safe (delta_peace <= 0), K is uniquely dominant trivially
    if delta_peace <= 0.0 and delta_risk > 0.0:
        return {
            "tau": tau,
            "eps": eps,
            "mu_0": mu_0,
            "p_B0_hostile": mu_0 / (mu_0 + (1.0 - mu_0) * eps),
            "z_posterior": 1.0 / (2.0 - eps),
            "delta_risk": delta_risk,
            "delta_peace": delta_peace,
            "asymptotic_risk_dom_ratio": (u["Q_KP"] - stage_safe.phi) / max(1e-12, stage_safe.p_k - u["Q_KK"]),
            "base_forces_K": True,
            "inductive_forces_K": True,
            "unique_K_all_rounds": True,
            "rounds": [],
        }

    # Base posterior at T_B = 0 that omega = hostile (where A plays K)
    p_B0 = mu_0 / (mu_0 + (1.0 - mu_0) * eps)
    z_m = 1.0 / (2.0 - eps)

    # Base condition: even if A played P whenever T_A >= 1, B strictly prefers K at T_B = 0
    # EU(K | T_B=0) - EU(P | T_B=0) = p_B0 * delta_risk_hostile - (1 - p_B0) * delta_peace
    # Using conservative delta_risk in hostile state = delta_risk (or >= delta_risk):
    base_forces_K = (p_B0 * delta_risk) > ((1.0 - p_B0) * delta_peace)

    # Inductive condition at T_A = m >= 1 (A knows omega = safe, puts prob z_m on T_B = m-1 playing K)
    inductive_forces_K = (delta_risk > 0.0) and ((z_m * delta_risk) > ((1.0 - z_m) * delta_peace))
    unique_K = base_forces_K and inductive_forces_K

    # Critical ratio delta_peace / delta_risk
    ratio_actual = delta_peace / delta_risk if delta_risk > 0 else float("inf")
    ratio_base_crit = p_B0 / max(1e-15, 1.0 - p_B0)
    ratio_ind_crit = 1.0 / max(1e-15, 1.0 - eps)

    # Asymptotic L -> inf risk-dominance ratio: (Q_KP - phi) / (p_k - Q_KK)
    asymp_num = u["Q_KP"] - stage_safe.phi
    asymp_den = stage_safe.p_k - u["Q_KK"]
    asymp_ratio = asymp_num / asymp_den if asymp_den > 0 else float("inf")

    rounds = []
    for m in range(1, max_rounds + 1):
        p_prev = ((1.0 - eps) ** (2 * m - 2)) * eps
        p_same = ((1.0 - eps) ** (2 * m - 1)) * eps
        posterior_lower = p_prev / (p_prev + p_same)
        margin_K_over_P = posterior_lower * delta_risk - (1.0 - posterior_lower) * delta_peace
        rounds.append({
            "round_m": m,
            "elapsed_time": (2 * m - 1) * tau,
            "posterior_partner_behind": posterior_lower,
            "margin_K_over_P": margin_K_over_P,
            "unique_best_response": "K" if (unique_K and margin_K_over_P > 0) else "P_possible",
        })

    return {
        "tau": tau,
        "eps": eps,
        "mu_0": mu_0,
        "p_B0_hostile": p_B0,
        "z_posterior": z_m,
        "delta_risk": delta_risk,
        "delta_peace": delta_peace,
        "ratio_peace_to_risk": ratio_actual,
        "ratio_base_crit": ratio_base_crit,
        "ratio_ind_crit": ratio_ind_crit,
        "asymptotic_risk_dom_ratio": asymp_ratio,
        "base_forces_K": base_forces_K,
        "inductive_forces_K": inductive_forces_K,
        "unique_K_all_rounds": unique_K,
        "rounds": rounds,
    }


# ---------------------------------------------------------------------------
# 4. Technological Singularity Commitment Problem (Theorem 2.2)
# ---------------------------------------------------------------------------

def poisson_tech_overtake_prob(
    lambda_A: float,
    lambda_B: float,
    delta_t: float,
    lead_jumps: int = 1,
    max_k: int = 80,
) -> float:
    """
    Exact Skellam upper-tail probability P(N_B(delta_t) - N_A(delta_t) >= lead_jumps)
    for independent homogeneous Poisson singularity arrival processes
    N_A ~ Poisson(lambda_A * delta_t) and N_B ~ Poisson(lambda_B * delta_t).

    Here lead_jumps >= 1 is the net jump count needed for B to neutralize A's
    first-strike technological superiority.
    """
    assert lead_jumps >= 1 and delta_t >= 0.0
    if delta_t == 0.0:
        return 0.0

    mu_A = lambda_A * delta_t
    mu_B = lambda_B * delta_t

    def poisson_pmf(k: int, mu: float) -> float:
        if mu == 0.0:
            return 1.0 if k == 0 else 0.0
        return math.exp(-mu + k * math.log(mu) - math.lgamma(k + 1))

    upper = max(max_k, int(mu_A + mu_B + 14.0 * math.sqrt(mu_A + mu_B + 1.0)) + lead_jumps + 12)
    pmf_A = [poisson_pmf(k, mu_A) for k in range(upper)]
    pmf_B = [poisson_pmf(k, mu_B) for k in range(upper)]

    tail_B = [0.0] * (upper + 1)
    acc = 0.0
    for j in range(upper - 1, -1, -1):
        acc += pmf_B[j]
        tail_B[j] = acc

    prob = 0.0
    for k_A in range(upper):
        needed_B = k_A + lead_jumps
        if needed_B < upper:
            prob += pmf_A[k_A] * tail_B[needed_B]
    return min(1.0, max(0.0, prob))


def preventive_war_relativistic(
    d_ly: float,
    lambda_A: float,
    lambda_B: float,
    lead_jumps: int = 1,
    v_strike: float = 0.85,
    p_k_rival: float = 0.95,
    p_def_transit: float = 0.50,
    eta_0: float = 0.02,
    g: float = 1.0,
    c_s: float = 0.2,
    L: float = 1000.0,
    c: float = 1.0,
) -> Dict[str, float]:
    """
    Relativistically exact Theorem 2.2 evaluation accounting for BOTH:
      - Immediate-strike blind window: tau_now = d/c (telemetry staleness) + d/v_strike (payload flight)
      - Waiting one verification round-trip: tau_wait = tau_now + 2*d/c.

    Immediate preventive strike dominates waiting iff:
      psi(tau_wait) * p_k_rival > eta_0 + psi(tau_now) * p_def_transit + (g + c_s) / L.
    """
    assert 0.0 < v_strike <= c
    tau_now = d_ly / c + d_ly / v_strike
    tau_wait = tau_now + 2.0 * d_ly / c

    psi_now = poisson_tech_overtake_prob(lambda_A, lambda_B, tau_now, lead_jumps=lead_jumps)
    psi_wait = poisson_tech_overtake_prob(lambda_A, lambda_B, tau_wait, lead_jumps=lead_jumps)

    wait_mortality = psi_wait * p_k_rival
    now_mortality_equiv = eta_0 + psi_now * p_def_transit + (g + c_s) / L

    return {
        "kappa": lambda_B * d_ly / c,
        "tau_now": tau_now,
        "tau_wait": tau_wait,
        "psi_now": psi_now,
        "psi_wait": psi_wait,
        "marginal_overtake_risk": psi_wait - psi_now,
        "wait_mortality": wait_mortality,
        "now_mortality_equiv": now_mortality_equiv,
        "preventive_strike_optimal": wait_mortality > now_mortality_equiv,
    }


# ---------------------------------------------------------------------------
# 5. Relativistic Repeated Game & Critical Cooperation Radius (Theorem 3.2)
# ---------------------------------------------------------------------------

def critical_cooperation_radius_finite(
    gamma_c: float,
    gamma_d: float,
    lambda_eff: float,
    lambda_tech: float,
    L_pun: float,
    p_0: float = 0.0,
    c: float = 1.0,
) -> float:
    """
    Theorem 3.2a (Finite-Punishment Repeated Game):
        d_coop* = [c / (2 * (lambda_eff + lambda_tech))] *
                  ln( ((1 - p_0) * (gamma_d + lambda_eff * L_pun)) / (gamma_d - gamma_c) )
    Note: For p_0 < 1, d_coop* -> +inf as L_pun -> +inf (finite-flow temptation
    cannot outweigh infinite extinction punishment).
    """
    assert gamma_d > gamma_c > 0.0
    assert lambda_eff > 0.0 and lambda_tech >= 0.0
    assert 0.0 <= p_0 <= 1.0

    ratio = ((1.0 - p_0) * (gamma_d + lambda_eff * L_pun)) / (gamma_d - gamma_c)
    if ratio <= 1.0:
        return 0.0
    return (c / (2.0 * (lambda_eff + lambda_tech))) * math.log(ratio)


def critical_cooperation_radius_axiom1(
    phi_c: float,
    phi_d: float,
    lambda_eff: float,
    lambda_tech: float,
    p_ret: float,
    p_0: float = 0.0,
    c: float = 1.0,
) -> float:
    """
    Theorem 3.2b (Strict Axiom 1 Survival-Scaled Repeated Game, L -> inf):
    When BOTH cooperative tension (hazard rate phi_c * L), defection risk-reduction
    (hazard rate phi_d * L < phi_c * L), and retaliatory punishment (p_ret * L)
    scale linearly with L, the extinction penalty L cancels identically, yielding
    a strictly finite, scale-invariant cooperation horizon under strict Axiom 1:
        d_coop*^{A1} = [c / (2 * (lambda_eff + lambda_tech))] *
                       ln( ((1 - p_0) * (lambda_eff * p_ret - phi_d)) / (phi_c - phi_d) )
    """
    assert phi_c > phi_d >= 0.0
    assert lambda_eff > 0.0 and lambda_tech >= 0.0
    assert 0.0 <= p_0 <= 1.0 and 0.0 <= p_ret <= 1.0

    num = (1.0 - p_0) * (lambda_eff * p_ret - phi_d)
    den = phi_c - phi_d
    if num <= den or num <= 0.0:
        return 0.0
    return (c / (2.0 * (lambda_eff + lambda_tech))) * math.log(num / den)


def repeated_game_values_axiom1(
    d: float,
    phi_c: float,
    phi_d: float,
    lambda_eff: float,
    lambda_tech: float,
    p_ret: float,
    p_0: float = 0.0,
    c: float = 1.0,
) -> Tuple[float, float]:
    """
    Direct continuous-time evaluation of survival-scaled V_C / L and V_dev(d) / L
    to independently verify Theorem 3.2b to machine precision.
    """
    tau2 = 2.0 * d / c
    v_c = -phi_c / lambda_eff
    blind_flow = (-phi_d / lambda_eff) * (1.0 - math.exp(-lambda_eff * tau2))
    p_lock = 1.0 - (1.0 - p_0) * math.exp(-lambda_tech * tau2)
    v_dom = -phi_d / lambda_eff
    continuation = math.exp(-lambda_eff * tau2) * (p_lock * v_dom - (1.0 - p_lock) * p_ret)
    return v_c, blind_flow + continuation


def repeated_game_values_finite(
    d: float,
    gamma_c: float,
    gamma_d: float,
    lambda_eff: float,
    lambda_tech: float,
    L_pun: float,
    p_0: float = 0.0,
    c: float = 1.0,
) -> Tuple[float, float]:
    """Direct evaluation of V_C and V_dev(d) for Theorem 3.2a verification."""
    tau2 = 2.0 * d / c
    v_c = gamma_c / lambda_eff
    blind_gain = (gamma_d / lambda_eff) * (1.0 - math.exp(-lambda_eff * tau2))
    p_lock = 1.0 - (1.0 - p_0) * math.exp(-lambda_tech * tau2)
    v_dom = gamma_d / lambda_eff
    continuation = math.exp(-lambda_eff * tau2) * (p_lock * v_dom - (1.0 - p_lock) * L_pun)
    return v_c, blind_gain + continuation


# ---------------------------------------------------------------------------
# 6. Cosmic MAD Deterrence & Swordholder Equilibrium (Theorem 4.1)
# ---------------------------------------------------------------------------

def deterrence_threshold(
    phi: float,
    q_exp: float,
    p_k: float,
    r_0: float,
    g: float,
    c_s: float,
    L: float,
) -> float:
    """
    Exact minimum dead-man's switch reliability pi_ret* for the 2-player stage
    game (Theorem 4.1):
        pi_ret* = max(0, 1 - (1 - phi + (g + c_s)/L) / ((1 - q_exp)*(1 - (1 - p_k)*r_0)))
    """
    s0 = (1.0 - q_exp) * (1.0 - (1.0 - p_k) * r_0)
    if s0 <= 0.0:
        return 0.0
    val = 1.0 - (1.0 - phi + (g + c_s) / L) / s0
    return max(0.0, min(1.0, val))


def swordholder_bayesian_equilibrium(
    mu_C: float,
    pi_committed: float,
    pi_weak: float,
    phi: float,
    q_exp: float,
    p_k: float,
    r_0: float,
    g: float,
    c_s: float,
    L: float,
    c_d: float = 0.5,
) -> Dict[str, object]:
    """Incomplete-information Swordholder Deterrence Game (Corollary 4.1.1)."""
    pi_star = deterrence_threshold(phi, q_exp, p_k, r_0, g, c_s, L)
    pi_eff = mu_C * pi_committed + (1.0 - mu_C) * pi_weak

    if pi_committed <= pi_star:
        mu_star = float("inf")
    elif pi_weak >= pi_star:
        mu_star = 0.0
    else:
        mu_star = (pi_star - pi_weak) / (pi_committed - pi_weak)

    deterred = pi_eff >= pi_star
    defender_ir = (p_k - phi) * L > c_d

    return {
        "pi_star": pi_star,
        "pi_eff": pi_eff,
        "mu_C_star": mu_star,
        "deterred": deterred,
        "defender_builds_deterrence": deterred and defender_ir,
        "equilibrium": "Cosmic MAD (Deterred)" if (deterred and defender_ir) else "Deterrence Collapse (Preemptive Strike)",
    }


# ---------------------------------------------------------------------------
# 7. Great Silence Light-Cone Exposure & Grabby Mask-Off Threshold (Ch. 5)
# ---------------------------------------------------------------------------

def broadcast_survival_probability(
    t_elapsed_yr: float,
    rho_civ: float,
    x_D: float,
    nu_loc: float,
    p_k: float,
    dim: int = 3,
    c_ly_per_yr: float = 1.0,
) -> float:
    """
    Theorem 5.1: Survival probability after elapsed time t_elapsed_yr since
    initial high-power emission in a spatial Poisson field (density rho_civ per
    ly^dim) with Hunter fraction x_D (within beacon detection range).
    """
    radius = c_ly_per_yr * t_elapsed_yr
    if dim == 3:
        vol = (4.0 / 3.0) * math.pi * (radius ** 3)
    elif dim == 2:
        vol = math.pi * (radius ** 2)
    else:
        raise ValueError("dim must be 2 or 3")
    expected_lethal_interceptors = rho_civ * vol * x_D * nu_loc * p_k
    return math.exp(-expected_lethal_interceptors)


def grabby_mask_off_threshold(
    rho_civ: float,
    x_G: float,
    x_D: float,
    v_exp: float,
    horizon_t: float,
    nu_loc: float,
    resource_value_per_vol: float,
    L: float,
    dim: int = 3,
) -> Dict[str, float]:
    """
    Theorem 5.2 (Consistent Clamped Grabby Mask-Off Threshold):
    Mutually consistent population shares x_G (Grabby expanders) and x_D (Hunters)
    with x_G + x_D <= 1.

    Simplifying first-order assumptions (explicitly documented in Section 5.2):
      - Open expansion assumes negligible Grabby-on-Grabby lethal mortality,
        isolating Hunter interception vs. hiding engulfment.
      - Expected uncontested volume uses single-radius overlap
        exp(-rho_civ * x_G * V(v_exp * T)) rather than two-bubble collision
        volume V(2 * v_exp * T) = 8 * V(v_exp * T).

    If civilization i hides over horizon T:
      - Engulfment probability by an expanding Grabby neighbor (density rho_civ * x_G):
            p_engulf = 1 - exp(-rho_civ * x_G * V(v_exp * T)).
    If civilization i expands openly at v_exp:
      - Expected uncontested volume captured (single-radius overlap factor):
            E[V_cap] = V(v_exp * T) * exp(-rho_civ * x_G * V(v_exp * T)).
      - Expected hunter interceptions in light cone:
            N_hunters = rho_civ * x_D * nu_loc * V(c * T).
      - Expansion beats hiding iff:
            [1 - exp(-N_hunters * p_k)] * L - resource_value_per_vol * E[V_cap] <= p_engulf * L
        giving the exact clamped ceiling p_k_max in [0, 1].
    """
    assert x_G >= 0.0 and x_D >= 0.0 and (x_G + x_D) <= 1.0 + 1e-12
    r_exp = v_exp * horizon_t
    r_light = 1.0 * horizon_t
    if dim == 3:
        vol_exp = (4.0 / 3.0) * math.pi * (r_exp ** 3)
        vol_light = (4.0 / 3.0) * math.pi * (r_light ** 3)
    else:
        vol_exp = math.pi * (r_exp ** 2)
        vol_light = math.pi * (r_light ** 2)

    n_hunters_cone = rho_civ * x_D * nu_loc * vol_light
    p_uncontested = math.exp(-rho_civ * x_G * vol_exp)
    p_engulfed = 1.0 - p_uncontested
    expected_v_cap = vol_exp * p_uncontested

    risk_budget = p_engulfed + (resource_value_per_vol * expected_v_cap) / L
    if risk_budget >= 1.0 or n_hunters_cone <= 0.0:
        p_k_max = 1.0
    else:
        p_k_max = min(1.0, max(0.0, -math.log(1.0 - risk_budget) / n_hunters_cone))

    return {
        "x_G": x_G,
        "x_D": x_D,
        "n_hunters_in_light_cone": n_hunters_cone,
        "p_engulfed_if_hiding": p_engulfed,
        "risk_budget": risk_budget,
        "max_tolerable_enemy_pk": p_k_max,
        "required_defense_dominance": 1.0 - p_k_max,
    }


if __name__ == "__main__":
    print("=== Cosmic Game Solvers Self-Check ===")
    p_rd = CosmicStageParams(L=1000.0, g=1.0, c_s=0.2, p_k=0.98, p_sim=0.55, q_exp=0.02, pi_ret=0.10, r_0=0.5, phi=0.05)
    em_rd = relativistic_email_game_analysis(0.05, 100.0, 1e-4, p_rd)
    print("Risk-dominant K Email Game collapses:", em_rd["unique_K_all_rounds"], "asymp_ratio:", round(em_rd["asymptotic_risk_dom_ratio"], 4))
    p_mad = CosmicStageParams(L=1000.0, g=1.0, c_s=0.2, p_k=0.98, p_sim=0.55, q_exp=0.02, pi_ret=0.60, r_0=0.5, phi=0.05)
    em_mad = relativistic_email_game_analysis(0.05, 100.0, 1e-4, p_mad)
    print("Risk-dominant P (MAD) Email Game collapses:", em_mad["unique_K_all_rounds"], "asymp_ratio:", round(em_mad["asymptotic_risk_dom_ratio"], 4))
    d_a1 = critical_cooperation_radius_axiom1(phi_c=0.0005, phi_d=0.0, lambda_eff=0.002, lambda_tech=0.005, p_ret=0.85, p_0=0.3)
    vc, vd = repeated_game_values_axiom1(d_a1, 0.0005, 0.0, 0.002, 0.005, 0.85, 0.3)
    print(f"Axiom-1 Scale-Invariant d_coop* = {d_a1:.4f} ly | residual = {abs(vc - vd):.2e}")
    mo = grabby_mask_off_threshold(5e-7, x_G=0.20, x_D=0.10, v_exp=0.35, horizon_t=400.0, nu_loc=0.85, resource_value_per_vol=1e-4, L=1e5)
    print("Consistent Mask-Off (x_G=0.20, x_D=0.10, v=0.35c):", {k: round(v, 4) for k, v in mo.items()})
