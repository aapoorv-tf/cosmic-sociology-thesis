"""
Evolutionary Game Theory & Replicator Dynamics for Cosmic Sociology
===================================================================
4-strategy nonlinear cosmic ecology on Delta^3:
  0: C (Cooperator / Open Broadcaster, optional broadcast upkeep c_C >= 0)
  1: H (Hider / Stealth Survivalist)
  2: D (Dark Forest Hunter / Preemptive Cleanser)
  3: S (Sentinel / Credible Deterrent)

Core Mathematical Architecture:
  1. Symmetric payoff-consistent state-dependent McKelvey-Palfrey Quantal
     Response Equilibrium (QRE) logit firing across ALL four targets
     j in {C, H, D, S}:
       p_strike_j(x_D) = sigmoid((u_strike_j(x_D) - u_refrain) / tau_br).
     Explicitly recognizes tau_br > 0 as a bounded-rationality decision-precision
     parameter (distinct from exact step-function rationality tau_br -> 0 on the
     flash-deterrence sliding manifold, where C overtakes H as tau_br -> 0).
  2. Exact EGT deterrence threshold pi_ret*^{EGT}(x_D) solved directly from
     A_DS^{strike}(x_D) = -phi_base * L (independent of g).
  3. Exact Maynard Smith 1st-order AND 2nd-order ESS classification in
     analyze_vertices().
  4. Attractor classification & adaptive boundary convergence:
     - Active strategy threshold 0.5% (0.005), explicitly labeling C+D+S
       (Deterrent Coexistence) and C+D (Flash-Deterred Open Mix).
     - Adaptive continuation (up to tau = 10,200) for slow boundary transients
       to eliminate finite-time artifacts near regime transitions.
     - Continuous 2D simplex separatrix integration for Theorem 8.3 bistability
       (eliminating zero-measure x_D = 0 boundary grid bias).
"""

from __future__ import annotations

import math
from dataclasses import dataclass
from typing import Dict, List, Optional, Tuple

STRATEGIES = ["C", "H", "D", "S"]


@dataclass
class EGTParams:
    # Axiom 1 & 2 core scales (consistent separable u = W - (1 - S) * L)
    L: float = 100.0          # Extinction penalty
    g: float = 3.0            # Peaceful cooperation/trade surplus
    b_res: float = 2.0        # Axiom 2 resource clearance bonus on kill
    c_s: float = 0.5          # Upfront strike energy cost
    c_d: float = 1.5          # Continuous deterrence upkeep cost (S)
    c_C: float = 0.0          # Optional active beacon broadcast upkeep cost (C)

    # Physical visibility & strike parameters
    nu_C: float = 0.90        # Detection prob of Cooperator (C)
    nu_S: float = 0.60        # Detection prob of Sentinel (S)
    nu_H: float = 0.12        # Passive waste-heat detection prob of Hider (H)
    nu_D: float = 0.12        # Passive stealth detection prob of Hunter (D)
    p_k: float = 0.96         # First-strike lethality
    p_sim: float = 0.55       # Simultaneous-strike direct lethality
    r_0: float = 0.35         # Counterattack risk if first strike misses

    # Key order parameters
    q_0: float = 0.005        # Exogenous background strike-exposure risk
    xi_flash: float = 0.05    # Endogenous strike-flash visibility to other Hunters
    N_obs: float = 6.0        # Effective number of neighboring observers
    pi_ret: float = 0.05      # Sentinel dead-man's switch retaliation lethality
    phi_base: float = 0.18    # Future Axiom 2 scarcity / tech-leap mortality hazard

    # Mode: "strategic" (state-dependent QRE logit best response on ALL targets)
    # or "blind" (hard-wired / legacy automated Berserker that always fires on detection)
    hunter_mode: str = "strategic"
    # Bounded-rationality McKelvey-Palfrey QRE logit firing temperature
    # (tau_br = 0.25 = 0.25% of L; substantive bounded-rationality parameter on
    # the flash-deterrence sliding manifold — see Section 6.1 sensitivity table!)
    tau_br: float = 0.25
    # Exploration / cultural-shift mutation rate mu >= 0
    mu: float = 0.0


def effective_exposure(p: EGTParams, x_D: float) -> float:
    """
    N-player Dark Forest exposure probability when firing in a population
    with Hunter fraction x_D:
        q_exp_eff(x_D) = q_0 + (1 - q_0) * (1 - exp(-N_obs * xi_flash * p_k * x_D))
    """
    endog = 1.0 - math.exp(-p.N_obs * p.xi_flash * p.p_k * max(0.0, x_D))
    return p.q_0 + (1.0 - p.q_0) * endog


def egt_deterrence_threshold(p: EGTParams, x_D: float) -> float:
    """
    Exact EGT deterrence threshold pi_ret*^{EGT}(x_D) solving
    A_DS^{strike}(x_D) = A_DS^{det} = -phi_base * L:
        pi_ret*^{EGT}(x_D) = max(0, 1 - ((1 - p_k*phi)*L + c_s) /
                                        (p_k*b_res + (1 - q_exp(x_D))*(1 - (1-p_k)*r_0)*L))
    """
    q_exp = effective_exposure(p, x_D)
    s0 = (1.0 - q_exp) * (1.0 - (1.0 - p.p_k) * p.r_0)
    num = (1.0 - p.p_k * p.phi_base) * p.L + p.c_s
    den = p.p_k * p.b_res + s0 * p.L
    if den <= 0.0:
        return 0.0
    return max(0.0, min(1.0, 1.0 - num / den))


def _sigmoid(z: float) -> float:
    if z >= 40.0:
        return 1.0
    if z <= -40.0:
        return 0.0
    return 1.0 / (1.0 + math.exp(-z))


def _strike_prob(u_strike: float, u_refrain: float, p: EGTParams) -> float:
    if p.hunter_mode == "blind":
        return 1.0
    if p.tau_br <= 0.0:
        return 1.0 if u_strike > u_refrain else 0.0
    return _sigmoid((u_strike - u_refrain) / p.tau_br)


def build_state_payoff_matrix(p: EGTParams, x_D: float) -> Tuple[List[List[float]], Dict[str, float]]:
    """
    Construct exact 4x4 state-dependent payoff matrix A(x_D) for {C, H, D, S}.
    In hunter_mode='strategic', upon detecting ANY undefended target (C, H) or
    Sentinel (S), Hunter D compares the exact conditional payoff of striking vs.
    refraining (-phi*L) and plays smooth rational best response.
    """
    L = p.L
    q_exp = effective_exposure(p, x_D)
    pi_star = egt_deterrence_threshold(p, x_D)
    u_ref = -p.phi_base * L

    # Conditional payoff to D of striking an undefended detected target (C or H):
    q_undef = 1.0 - (1.0 - q_exp) * (1.0 - (1.0 - p.p_k) * p.r_0)
    u_strike_undef = p.p_k * p.b_res - p.c_s - q_undef * L - (1.0 - p.p_k) * p.phi_base * L
    p_str_U = _strike_prob(u_strike_undef, u_ref, p)

    # Conditional payoff to D of striking a detected Sentinel (S):
    q_DS = 1.0 - (1.0 - q_exp) * (1.0 - p.pi_ret) * (1.0 - (1.0 - p.p_k) * p.r_0)
    u_strike_S = (1.0 - p.pi_ret) * p.p_k * p.b_res - p.c_s - q_DS * L - (1.0 - p.p_k) * p.phi_base * L
    p_str_S = _strike_prob(u_strike_S, u_ref, p)

    # Row 0: Cooperator (C), paying optional broadcast upkeep c_C >= 0
    A_CC = p.nu_C * p.g - p.c_C - p.phi_base * L
    A_CH = -p.c_C - p.phi_base * L
    A_CD = -p.c_C - p_str_U * p.nu_C * p.p_k * L - (1.0 - p_str_U * p.nu_C * p.p_k) * p.phi_base * L
    A_CS = p.nu_C * p.nu_S * p.g - p.c_C - p.phi_base * L

    # Row 1: Hider (H)
    A_HC = -p.phi_base * L
    A_HH = -p.phi_base * L
    A_HD = -p_str_U * p.nu_H * p.p_k * L - (1.0 - p_str_U * p.nu_H * p.p_k) * p.phi_base * L
    A_HS = -p.phi_base * L

    # Row 2: Dark Forest Hunter (D)
    A_DC = p.nu_C * (p_str_U * u_strike_undef + (1.0 - p_str_U) * u_ref) + (1.0 - p.nu_C) * u_ref
    A_DH = p.nu_H * (p_str_U * u_strike_undef + (1.0 - p_str_U) * u_ref) + (1.0 - p.nu_H) * u_ref

    # D vs D: four mutually exclusive detection cases; firing uses p_str_U
    p_only = p.nu_D * (1.0 - p.nu_D)
    p_both = p.nu_D * p.nu_D
    p_neither = (1.0 - p.nu_D) * (1.0 - p.nu_D)

    u_only_me = p_str_U * u_strike_undef + (1.0 - p_str_U) * u_ref
    u_only_them = p_str_U * (-p.p_k * L - (1.0 - p.p_k) * p.phi_base * L) + (1.0 - p_str_U) * u_ref
    q_sim = 1.0 - (1.0 - p.p_sim) * (1.0 - q_exp)
    u_both_fire = -p.c_s + p.p_k * (1.0 - p.p_sim) * p.b_res - q_sim * L
    u_both = (
        (p_str_U ** 2) * u_both_fire
        + p_str_U * (1.0 - p_str_U) * u_strike_undef
        + (1.0 - p_str_U) * p_str_U * (-p.p_k * L - (1.0 - p.p_k) * p.phi_base * L)
        + ((1.0 - p_str_U) ** 2) * u_ref
    )
    A_DD = p_only * (u_only_me + u_only_them) + p_both * u_both + p_neither * u_ref

    A_DS = p.nu_S * (p_str_S * u_strike_S + (1.0 - p_str_S) * u_ref) + (1.0 - p.nu_S) * u_ref

    # Row 3: Sentinel (S)
    A_SC = p.nu_C * p.nu_S * p.g - p.c_d - p.phi_base * L
    A_SH = -p.c_d - p.phi_base * L
    A_SD = -p.c_d - p_str_S * p.nu_S * p.p_k * L - (1.0 - p_str_S * p.nu_S * p.p_k) * p.phi_base * L
    A_SS = (p.nu_S ** 2) * p.g - p.c_d - p.phi_base * L

    A = [
        [A_CC, A_CH, A_CD, A_CS],
        [A_HC, A_HH, A_HD, A_HS],
        [A_DC, A_DH, A_DD, A_DS],
        [A_SC, A_SH, A_SD, A_SS],
    ]
    meta = {
        "q_exp_eff": q_exp,
        "pi_star_egt": pi_star,
        "p_strike_U": p_str_U,
        "p_strike_S": p_str_S,
        "q_strike_undef": q_undef,
    }
    return A, meta


def mat_vec(A: List[List[float]], x: List[float]) -> List[float]:
    return [sum(row[j] * x[j] for j in range(len(x))) for row in A]


def dot(u: List[float], v: List[float]) -> float:
    return sum(a * b for a, b in zip(u, v))


def fitness_vector(p: EGTParams, x: List[float]) -> List[float]:
    A, _ = build_state_payoff_matrix(p, x[2])
    return mat_vec(A, x)


def analyze_vertices(p: EGTParams, tol: float = 1e-9, eps_ess: float = 1e-5) -> Dict[str, Dict[str, object]]:
    """
    Exact Maynard Smith 1st-order AND 2nd-order ESS classification at every
    pure monomorphic vertex e_i.
    """
    results = {}
    for i in range(4):
        e_i = [1.0 if k == i else 0.0 for k in range(4)]
        f = fitness_vector(p, e_i)
        invaders_1st = []
        invaders_2nd = []
        is_nash = True
        is_ess = True

        for j in range(4):
            if j == i:
                continue
            diff = f[j] - f[i]
            if diff > tol:
                is_nash = False
                is_ess = False
                invaders_1st.append((STRATEGIES[j], diff))
            elif abs(diff) <= tol:
                x_mix = e_i[:]
                x_mix[i] = 1.0 - eps_ess
                x_mix[j] = eps_ess
                f_mix = fitness_vector(p, x_mix)
                if f_mix[j] >= f_mix[i] - 1e-12:
                    is_ess = False
                    invaders_2nd.append((STRATEGIES[j], (f_mix[j] - f_mix[i]) / eps_ess))

        results[STRATEGIES[i]] = {
            "self_payoff": f[i],
            "is_nash": is_nash,
            "is_ess": is_ess,
            "invaders_1st": invaders_1st,
            "invaders_2nd": invaders_2nd,
        }
    return results


# ---------------------------------------------------------------------------
# Fast State-Dependent Replicator-Mutator RK4 Integrator
# ---------------------------------------------------------------------------

def integrate_replicator(
    p: EGTParams,
    x0: List[float],
    t_max: float = 1400.0,
    dt: float = 0.08,
    normalize_rate: bool = True,
    record_stride: int = 10,
    active_threshold: float = 0.005,
    early_stop: bool = False,
) -> Dict[str, object]:
    """
    Integrate state-dependent 4-strategy replicator-mutator dynamics on Delta^3
    via 4th-order Runge-Kutta (RK4), matching build_state_payoff_matrix() to
    machine precision.
    """
    s0 = sum(x0)
    x_0, x_1, x_2, x_3 = x0[0] / s0, x0[1] / s0, x0[2] / s0, x0[3] / s0

    A0, _ = build_state_payoff_matrix(p, 0.0)
    A1, _ = build_state_payoff_matrix(p, 1.0)
    max_abs = max(
        max(abs(val) for row in A0 for val in row),
        max(abs(val) for row in A1 for val in row),
    )
    scale = max(1.0, max_abs / 10.0) if normalize_rate else 1.0
    inv_s = 1.0 / scale

    # Constant matrix entries scaled by inv_s
    a00, a01, a03 = A0[0][0] * inv_s, A0[0][1] * inv_s, A0[0][3] * inv_s
    a10, a11, a13 = A0[1][0] * inv_s, A0[1][1] * inv_s, A0[1][3] * inv_s
    a30, a31, a33 = A0[3][0] * inv_s, A0[3][1] * inv_s, A0[3][3] * inv_s

    L = p.L
    nu_C, nu_H, nu_D, nu_S = p.nu_C, p.nu_H, p.nu_D, p.nu_S
    p_k, p_sim, r_0 = p.p_k, p.p_sim, p.r_0
    b_res, c_s, c_d, c_C, phi_b = p.b_res, p.c_s, p.c_d, p.c_C, p.phi_base
    q_0, pi_ret = p.q_0, p.pi_ret
    exp_k = -p.N_obs * p.xi_flash * p_k
    one_m_q0 = 1.0 - q_0
    one_m_miss_r = 1.0 - (1.0 - p_k) * r_0
    one_m_psim = 1.0 - p_sim
    one_m_piret = 1.0 - pi_ret
    p_only = nu_D * (1.0 - nu_D)
    p_both = nu_D * nu_D
    p_neith = (1.0 - nu_D) * (1.0 - nu_D)
    is_blind = p.hunter_mode == "blind"
    tau_br = p.tau_br
    mu = p.mu

    u_ref = -phi_b * L
    u_ambush = -p_k * L - (1.0 - p_k) * phi_b * L
    u_str_u_const = p_k * b_res - c_s - (1.0 - p_k) * phi_b * L
    u_str_s_const = one_m_piret * p_k * b_res - c_s - (1.0 - p_k) * phi_b * L
    u_both_const = -c_s + p_k * one_m_psim * b_res
    one_m_nuC = 1.0 - nu_C
    one_m_nuH = 1.0 - nu_H
    one_m_nuS = 1.0 - nu_S
    phi_L = phi_b * L

    def rhs_fast(c0: float, c1: float, c2: float, c3: float) -> Tuple[float, float, float, float]:
        q_exp = q_0 + one_m_q0 * (1.0 - math.exp(exp_k * (c2 if c2 > 0.0 else 0.0)))
        one_m_q = 1.0 - q_exp
        q_u = 1.0 - one_m_q * one_m_miss_r
        q_ds = 1.0 - one_m_q * one_m_piret * one_m_miss_r
        q_sim = 1.0 - one_m_psim * one_m_q

        u_su = u_str_u_const - q_u * L
        u_ss = u_str_s_const - q_ds * L

        if is_blind:
            p_su = 1.0
            p_ss = 1.0
        elif tau_br <= 0.0:
            p_su = 1.0 if u_su > u_ref else 0.0
            p_ss = 1.0 if u_ss > u_ref else 0.0
        else:
            zu = (u_su - u_ref) / tau_br
            p_su = 1.0 if zu >= 40.0 else (0.0 if zu <= -40.0 else 1.0 / (1.0 + math.exp(-zu)))
            zs = (u_ss - u_ref) / tau_br
            p_ss = 1.0 if zs >= 40.0 else (0.0 if zs <= -40.0 else 1.0 / (1.0 + math.exp(-zs)))

        om_su = 1.0 - p_su
        om_ss = 1.0 - p_ss

        a02 = (-c_C - p_su * nu_C * p_k * L - (1.0 - p_su * nu_C * p_k) * phi_L) * inv_s
        a12 = (-p_su * nu_H * p_k * L - (1.0 - p_su * nu_H * p_k) * phi_L) * inv_s
        a32 = (-c_d - p_ss * nu_S * p_k * L - (1.0 - p_ss * nu_S * p_k) * phi_L) * inv_s

        u_me = p_su * u_su + om_su * u_ref
        u_th = p_su * u_ambush + om_su * u_ref
        u_bf = u_both_const - q_sim * L
        u_b = (p_su * p_su) * u_bf + p_su * om_su * (u_su + u_ambush) + (om_su * om_su) * u_ref

        a20 = (nu_C * u_me + one_m_nuC * u_ref) * inv_s
        a21 = (nu_H * u_me + one_m_nuH * u_ref) * inv_s
        a22 = (p_only * (u_me + u_th) + p_both * u_b + p_neith * u_ref) * inv_s
        a23 = (nu_S * (p_ss * u_ss + om_ss * u_ref) + one_m_nuS * u_ref) * inv_s

        f0 = a00 * c0 + a01 * c1 + a02 * c2 + a03 * c3
        f1 = a10 * c0 + a11 * c1 + a12 * c2 + a13 * c3
        f2 = a20 * c0 + a21 * c1 + a22 * c2 + a23 * c3
        f3 = a30 * c0 + a31 * c1 + a32 * c2 + a33 * c3

        avg = c0 * f0 + c1 * f1 + c2 * f2 + c3 * f3
        if mu > 0.0:
            q_mu = 0.25 * mu
            return (
                c0 * (f0 - avg) + q_mu - mu * c0,
                c1 * (f1 - avg) + q_mu - mu * c1,
                c2 * (f2 - avg) + q_mu - mu * c2,
                c3 * (f3 - avg) + q_mu - mu * c3,
            )
        return (
            c0 * (f0 - avg),
            c1 * (f1 - avg),
            c2 * (f2 - avg),
            c3 * (f3 - avg),
        )

    steps = int(round(t_max / dt))
    half_dt = 0.5 * dt
    sixth_dt = dt / 6.0
    times = [0.0]
    traj = [[x_0, x_1, x_2, x_3]]
    early_stopped = False

    for step in range(1, steps + 1):
        k10, k11, k12, k13 = rhs_fast(x_0, x_1, x_2, x_3)
        y0 = x_0 + half_dt * k10; y1 = x_1 + half_dt * k11; y2 = x_2 + half_dt * k12; y3 = x_3 + half_dt * k13
        if y0 < 0.0: y0 = 0.0
        if y1 < 0.0: y1 = 0.0
        if y2 < 0.0: y2 = 0.0
        if y3 < 0.0: y3 = 0.0
        s = 1.0 / (y0 + y1 + y2 + y3)
        y0 *= s; y1 *= s; y2 *= s; y3 *= s

        k20, k21, k22, k23 = rhs_fast(y0, y1, y2, y3)
        y0 = x_0 + half_dt * k20; y1 = x_1 + half_dt * k21; y2 = x_2 + half_dt * k22; y3 = x_3 + half_dt * k23
        if y0 < 0.0: y0 = 0.0
        if y1 < 0.0: y1 = 0.0
        if y2 < 0.0: y2 = 0.0
        if y3 < 0.0: y3 = 0.0
        s = 1.0 / (y0 + y1 + y2 + y3)
        y0 *= s; y1 *= s; y2 *= s; y3 *= s

        k30, k31, k32, k33 = rhs_fast(y0, y1, y2, y3)
        y0 = x_0 + dt * k30; y1 = x_1 + dt * k31; y2 = x_2 + dt * k32; y3 = x_3 + dt * k33
        if y0 < 0.0: y0 = 0.0
        if y1 < 0.0: y1 = 0.0
        if y2 < 0.0: y2 = 0.0
        if y3 < 0.0: y3 = 0.0
        s = 1.0 / (y0 + y1 + y2 + y3)
        y0 *= s; y1 *= s; y2 *= s; y3 *= s

        k40, k41, k42, k43 = rhs_fast(y0, y1, y2, y3)

        x_0 = x_0 + sixth_dt * (k10 + 2.0 * k20 + 2.0 * k30 + k40)
        x_1 = x_1 + sixth_dt * (k11 + 2.0 * k21 + 2.0 * k31 + k41)
        x_2 = x_2 + sixth_dt * (k12 + 2.0 * k22 + 2.0 * k32 + k42)
        x_3 = x_3 + sixth_dt * (k13 + 2.0 * k23 + 2.0 * k33 + k43)
        if x_0 < 0.0: x_0 = 0.0
        if x_1 < 0.0: x_1 = 0.0
        if x_2 < 0.0: x_2 = 0.0
        if x_3 < 0.0: x_3 = 0.0
        s = 1.0 / (x_0 + x_1 + x_2 + x_3)
        x_0 *= s; x_1 *= s; x_2 *= s; x_3 *= s

        if step % record_stride == 0 or step == steps:
            times.append(step * dt)
            traj.append([x_0, x_1, x_2, x_3])

        # Optional exact early fixed-point exit once residual velocity < 1e-7 (after burn-in tau >= 250)
        if early_stop and step % 200 == 0 and step * dt >= 250.0:
            max_vel = max(abs(k10), abs(k11), abs(k12), abs(k13))
            if max_vel < 1e-7:
                early_stopped = True
                if times[-1] < step * dt:
                    times.append(step * dt)
                    traj.append([x_0, x_1, x_2, x_3])
                n_cur = len(traj)
                for pad in range(max(4, n_cur // 2)):
                    times.append(step * dt + (pad + 1) * dt * record_stride)
                    traj.append([x_0, x_1, x_2, x_3])
                break

    x = [x_0, x_1, x_2, x_3]

    # Mid-window [0.45, 0.70] vs late-window [0.75, 1.00] damping test
    n_rec = len(traj)
    mid_slice = traj[max(1, int(0.45 * n_rec)): max(2, int(0.70 * n_rec))]
    late_slice = traj[max(1, int(0.75 * n_rec)):]
    nt = len(late_slice)
    nm = len(mid_slice)

    mid_means = [sum(pt[i] for pt in mid_slice) / nm for i in range(4)]
    means = [sum(pt[i] for pt in late_slice) / nt for i in range(4)]
    stds = [math.sqrt(sum((pt[i] - means[i]) ** 2 for pt in late_slice) / nt) for i in range(4)]
    mid_amp = max(max(pt[i] for pt in mid_slice) - min(pt[i] for pt in mid_slice) for i in range(4))
    late_amp = max(max(pt[i] for pt in late_slice) - min(pt[i] for pt in late_slice) for i in range(4))
    max_std = max(stds)
    window_drift = max(abs(means[i] - mid_means[i]) for i in range(4))

    # Require genuine oscillatory reversals (at least 2 interior local maxima in late window)
    # so slow monotonic transitions across manifolds are NEVER mislabeled as cycles!
    max_peaks = 0
    for si in range(4):
        series = [pt[si] for pt in late_slice]
        peaks = sum(
            1 for idx in range(1, len(series) - 1)
            if series[idx] > series[idx - 1] and series[idx] > series[idx + 1]
            and (series[idx] - min(series)) > 0.03
        )
        if peaks > max_peaks:
            max_peaks = peaks

    is_persistent_cycle = (
        (max_peaks >= 2) and (max_std > 0.025) and (late_amp >= 0.80 * mid_amp) and (late_amp > 0.06)
    )

    if is_persistent_cycle:
        attractor = "Cyclic Era (S->C->D->S)"
    else:
        dom_idx = max(range(4), key=lambda i: means[i])
        active = [STRATEGIES[i] for i in range(4) if means[i] > active_threshold]
        if len(active) == 1 and means[dom_idx] > 0.985:
            labels = {
                0: "Pure Cooperator (C)",
                1: "Pure Hider (H)",
                2: "Pure Dark Forest (D)",
                3: "Pure Sentinel (S)",
            }
            attractor = labels[dom_idx]
        else:
            key_str = "+".join(active)
            if key_str == "H+D":
                attractor = "Quiet Forest (H+D)" if means[1] >= 0.70 else "Stealth Mix (H+D)"
            elif key_str == "D+S":
                attractor = "Cosmic MAD (S+D)"
            elif key_str == "C+D+S":
                attractor = "Deterrent Coexistence (C+D+S)"
            elif key_str == "C+D":
                attractor = "Flash-Deterred Open (C+D)"
            else:
                attractor = f"Polymorphic ({key_str})"

    return {
        "times": times,
        "traj": traj,
        "final": x,
        "tail_mean": means,
        "tail_std": stds,
        "mid_amp": mid_amp,
        "late_amp": late_amp,
        "window_drift": window_drift,
        "early_stopped": early_stopped,
        "is_persistent_cycle": is_persistent_cycle,
        "attractor": attractor,
        "time_scale_factor": scale,
    }


def _sweep_row_worker(args: Tuple[float, List[float], EGTParams, float]) -> Tuple[List[str], List[List[float]], List[List[float]]]:
    pi_ret, xi_vals, bp, t_max = args
    row_reg = []
    row_means = []
    row_stds = []
    for xi in xi_vals:
        p = EGTParams(
            L=bp.L, g=bp.g, b_res=bp.b_res, c_s=bp.c_s, c_d=bp.c_d, c_C=bp.c_C,
            nu_C=bp.nu_C, nu_S=bp.nu_S, nu_H=bp.nu_H, nu_D=bp.nu_D,
            p_k=bp.p_k, p_sim=bp.p_sim, r_0=bp.r_0,
            q_0=bp.q_0, xi_flash=xi, N_obs=bp.N_obs,
            pi_ret=pi_ret, phi_base=bp.phi_base,
            hunter_mode=bp.hunter_mode, tau_br=bp.tau_br, mu=bp.mu,
        )
        res = integrate_replicator(
            p, [0.25, 0.25, 0.25, 0.25], t_max=t_max, dt=0.12, record_stride=25, early_stop=True
        )
        # Adaptive asymptotic continuation for slow boundary transients (eliminates
        # finite-time artifacts such as the xi = 0.1174 stripe in Fig. 3A!)
        near_cutoff = any(0.001 < m < 0.015 for m in res["tail_mean"])
        if (not res["early_stopped"]) and (not res["is_persistent_cycle"]) and (res["window_drift"] > 2e-4 or near_cutoff):
            res = integrate_replicator(
                p, res["final"], t_max=8000.0, dt=0.12, record_stride=50, early_stop=True
            )
        row_reg.append(res["attractor"])
        row_means.append(res["tail_mean"])
        row_stds.append(res["tail_std"])
    return row_reg, row_means, row_stds


def compute_bistability_separatrix_area(
    p: EGTParams,
    n_xd_slices: int = 120,
    bisect_tol: float = 1e-5,
    t_max: float = 3500.0,
    dt: float = 0.12,
) -> Dict[str, object]:
    """
    Compute the EXACT continuous 2D simplex area fraction of the Open Cooperation
    basin (C -> 1) vs. Permanent Silence basin (H -> 1) on the (C, H, D) simplex
    Delta^2 via interior separatrix bisection + composite trapezoidal quadrature.

    Eliminates zero-measure 1D boundary bias from discrete grids starting at x_D = 0:
        f_open_2D = 2 * integral_0^1 max(0, (1 - x_D) - x_C*(x_D)) dx_D.
    Note: At x_D > 0, x_H is bounded away from 0 by eps_H = 1e-4 so trajectories
    stay strictly in the interior of Delta^2 (never artificially pinned on the
    x_H = 0 invariant edge when mu = 0).
    """
    edge_saddle = p.c_C / (p.nu_C * p.g) if (p.nu_C * p.g > 0) else 1.0
    eps_H = 1e-4

    def converges_to_C(xc: float, xd: float) -> bool:
        xh = 1.0 - xc - xd
        if xh <= 0.0:
            return False
        sim = integrate_replicator(
            p, [xc, xh, xd, 0.0], t_max=t_max, dt=dt, record_stride=500, early_stop=True
        )
        return sim["final"][0] > 0.5

    # Step 1: Bracket maximum interior x_D for which ANY interior x_C <= 1 - x_D - eps_H converges to C
    xd_hi = 0.005
    while xd_hi < 0.90 and converges_to_C(1.0 - xd_hi - eps_H, xd_hi):
        xd_hi += 0.005
    lo_d, hi_d = max(0.0, xd_hi - 0.005), xd_hi
    for _ in range(20):
        mid_d = 0.5 * (lo_d + hi_d)
        if converges_to_C(1.0 - mid_d - eps_H, mid_d):
            lo_d = mid_d
        else:
            hi_d = mid_d
    xd_max = lo_d

    # Step 2: Bisect exact separatrix x_C*(x_D) at n_xd_slices + 1 nodes in [0, xd_max]
    sep_xd: List[float] = []
    sep_xc: List[float] = []
    widths: List[float] = []

    for k in range(n_xd_slices + 1):
        xd = xd_max * (k / n_xd_slices)
        if k == 0:
            xc_star = edge_saddle
        elif k == n_xd_slices:
            xc_star = 1.0 - xd
        else:
            lo_c = edge_saddle
            hi_c = 1.0 - xd - eps_H
            if hi_c <= lo_c or not converges_to_C(hi_c, xd):
                xc_star = 1.0 - xd
            else:
                while (hi_c - lo_c) > bisect_tol:
                    mid_c = 0.5 * (lo_c + hi_c)
                    if converges_to_C(mid_c, xd):
                        hi_c = mid_c
                    else:
                        lo_c = mid_c
                xc_star = 0.5 * (lo_c + hi_c)
        sep_xd.append(xd)
        sep_xc.append(xc_star)
        widths.append(max(0.0, (1.0 - xd) - xc_star))

    # Composite trapezoidal rule for integral_0^{xd_max} width(x_D) dx_D
    area_open = 0.0
    for k in range(n_xd_slices):
        dx = sep_xd[k + 1] - sep_xd[k]
        area_open += 0.5 * (widths[k] + widths[k + 1]) * dx

    # Total 2D simplex area = 0.5 -> area fraction = 2 * area_open
    frac_open = min(1.0, max(0.0, 2.0 * area_open))
    return {
        "edge_saddle_xC": edge_saddle,
        "xd_max": xd_max,
        "sep_xd": sep_xd,
        "sep_xc": sep_xc,
        "open_area_frac": frac_open,
        "silent_area_frac": 1.0 - frac_open,
    }


def sweep_egt_phase_diagram(
    xi_vals: List[float],
    pi_ret_vals: List[float],
    base_params: Optional[EGTParams] = None,
    t_max: float = 2200.0,
    max_workers: Optional[int] = None,
) -> Dict[str, object]:
    """
    Sweep (xi_flash, pi_ret) grid to true asymptotic convergence using
    multi-core ProcessPoolExecutor across rows.
    """
    from concurrent.futures import ProcessPoolExecutor

    bp = base_params or EGTParams()
    tasks = [(pi_ret, xi_vals, bp, t_max) for pi_ret in pi_ret_vals]

    with ProcessPoolExecutor(max_workers=max_workers) as ex:
        rows = list(ex.map(_sweep_row_worker, tasks))

    grid_regime = [r[0] for r in rows]
    grid_means = [r[1] for r in rows]
    grid_stds = [r[2] for r in rows]

    # Exact analytical EGT deterrence threshold pi_star(x_D=0)
    pi_star_xD0 = egt_deterrence_threshold(bp, 0.0)
    return {
        "xi_vals": xi_vals,
        "pi_ret_vals": pi_ret_vals,
        "regimes": grid_regime,
        "means": grid_means,
        "stds": grid_stds,
        "pi_star_xD0": pi_star_xD0,
    }


if __name__ == "__main__":
    print("=== State-Dependent 4-Strategy QRE EGT Self-Check (phi_base = 0.18) ===")
    scenarios = {
        "1. Pure Dark Forest (xi=0.005, pi=0.05)": EGTParams(xi_flash=0.005, pi_ret=0.05, phi_base=0.18, mu=1e-4),
        "2. Quiet Forest (xi=0.25, pi=0.05, phi=0.18)": EGTParams(xi_flash=0.25, pi_ret=0.05, phi_base=0.18, mu=1e-4),
        "3. Cosmic MAD Armed Peace (xi=0.01, pi=0.80, c_d=1.5)": EGTParams(xi_flash=0.01, pi_ret=0.80, phi_base=0.18, c_d=1.5, g=3.0, mu=1e-4),
        "4a. Cyclic Era (xi=0.01, pi=0.80, c_d=0.6, g=5.0, mu=1e-4)": EGTParams(xi_flash=0.01, pi_ret=0.80, phi_base=0.18, c_d=0.6, g=5.0, mu=1e-4),
        "4b. Post-Hopf Static C+D+S (xi=0.15, pi=0.80, c_d=0.6, g=5.0)": EGTParams(xi_flash=0.15, pi_ret=0.80, phi_base=0.18, c_d=0.6, g=5.0, mu=1e-4),
        "5. Blind Berserkers (xi=0.01, pi=0.85, blind)": EGTParams(xi_flash=0.01, pi_ret=0.85, phi_base=0.18, hunter_mode="blind", mu=1e-4),
        "6a. Post-Scarcity Legacy-D, c_C=0 (H NOT ESS)": EGTParams(q_0=0.01, xi_flash=0.02, pi_ret=0.05, phi_base=0.002, c_C=0.0, hunter_mode="blind", mu=0.0),
        "6b. Post-Scarcity Legacy-D, c_C=0.4 (H & C BOTH ESS)": EGTParams(q_0=0.01, xi_flash=0.02, pi_ret=0.05, phi_base=0.002, c_C=0.4, hunter_mode="blind", mu=0.0),
    }
    for name, params in scenarios.items():
        verts = analyze_vertices(params)
        ess_list = [k for k, v in verts.items() if v["is_ess"]]
        nash_list = [k for k, v in verts.items() if v["is_nash"]]
        x_init = [0.40, 0.50, 0.10, 0.0] if "Post-Scarcity" in name else [0.25, 0.25, 0.25, 0.25]
        sim = integrate_replicator(params, x_init, t_max=1600.0, dt=0.08, record_stride=20)
        print(f"\n[{name}]")
        print(f"  pi_star(x_D=0)={egt_deterrence_threshold(params, 0.0):.4f} | Nash={nash_list} | True ESS={ess_list}")
        print(f"  Attractor: {sim['attractor']} | mean={[round(v, 4) for v in sim['tail_mean']]} | mid_amp={sim['mid_amp']:.4f}, late_amp={sim['late_amp']:.4f}")
