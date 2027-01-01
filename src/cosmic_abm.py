"""
Spatial Relativistic Light-Cone Agent-Based Model & Reduced-Form Commons
========================================================================
Chapter 7 simulation suite:

1. Reduced-Form Weaponized Cosmological Commons Dynamical System (Section 7.2):
   - Unified birth law across ALL three regimes: beta * max(0, (M - R_tot) / M0)
     (new civilizations emerge strictly within unused habitable cosmic capacity).
   - Explicit 3-ODE system (dM/dt, dN/dt, dR_civ/dt), clearly presented as a
     reduced-form dynamical model of the uncoordinated strike externality.

2. 2D Strictly Causal Relativistic Light-Cone ABM (Section 7.1):
   - Strict physical locality: M_current is decremented ONLY at STRIKE_IMPACT
     (when the relativistic weapon physically hits its target), NEVER at launch!
   - Binding Axiom 2 scarcity ceiling calibrated so clean-strike regimes 1-4
     genuinely experience resource saturation over T = 2000 yr.
   - Probabilistic Hunter deterrence perception (miscalculation/probing prob
     p_miscalc = 0.06 even at strong MAD) replaces hard-coded Sentinel immunity,
     generating live relativistic dead-man's switch retaliations.
   - Dual electromagnetic visibility tracking:
       * open_broadcaster_frac: (C + G) / N_alive
       * total_em_visible_frac: (C + S + G) / N_alive (honestly counting S!)
   - Unified return_snapshot=True mode guarantees Figure 5B runs the EXACT
     full causality-verified ABM engine.
"""

from __future__ import annotations

import heapq
import math
import random
from dataclasses import dataclass, field
from typing import Dict, List, Optional, Tuple


# ---------------------------------------------------------------------------
# 1. Reduced-Form Weaponized Cosmological Commons System (Section 7.2)
# ---------------------------------------------------------------------------

@dataclass
class CommonsParams:
    M0: float = 1000.0               # Initial usable cosmic matter-energy
    N0: float = 40.0                 # Initial number of surviving civilizations
    R_per_civ0: float = 2.0          # Initial resource demand per civilization
    g_growth: float = 0.012          # Axiom 2 exponential growth rate of demand
    strike_damage_M: float = 14.0    # Irreversible matter-energy destroyed per strike
    base_strike_rate: float = 0.025  # Baseline Dark Forest strike rate per civ per unit time
    scarcity_amp: float = 4.0        # Feedback amplification of strikes as rho -> 1
    p_kill_per_strike: float = 0.85  # Civilizations eliminated per strike
    birth_rate: float = 0.10         # Unified astrobiological emergence scale beta
    starv_rate: float = 0.18         # Scarcity attrition coefficient mu_starv
    R_cap_intensive: float = 10.0    # Per-civ intensive cap when Axiom 2 is relaxed


def simulate_weaponized_commons(
    p: CommonsParams,
    mode: str = "uncoordinated_strikes",
    t_max: float = 250.0,
    dt: float = 0.25,
) -> Dict[str, List[float]]:
    """
    Integrate the 3-ODE reduced-form Weaponized Commons system (M, N, R_civ)
    using an IDENTICAL birth law beta * max(0, (M - R_tot) / M0) across all modes:
      - "uncoordinated_strikes": Myopic Dark Forest strikes escalate with
        scarcity rho = min(2, R_tot / M), depleting M(t) irreversibly.
      - "cooperative_restraint": Zero offensive strikes (M stays at M0),
        but Axiom 2 growth still hits carrying capacity M0.
      - "intensive_escape": Zero offensive strikes AND Axiom 2 relaxed
        via logistic saturation R_civ -> R_cap_intensive.
    """
    steps = int(round(t_max / dt))
    M = p.M0
    N = p.N0
    R_civ = p.R_per_civ0

    ts = [0.0]
    Ms = [M]
    Ns = [N]
    Rs = [R_civ]
    rhos = [min(2.0, (N * R_civ) / max(M, 1e-6))]
    cum_strikes = [0.0]
    total_strikes = 0.0

    for step in range(1, steps + 1):
        t = step * dt
        R_tot = N * R_civ
        rho = min(2.0, R_tot / max(M, 1e-6))
        overload = max(0.0, rho - 1.0)

        # Unified birth law across ALL regimes: births occur strictly in unused capacity (M - R_tot) > 0
        births = p.birth_rate * max(0.0, (M - R_tot) / p.M0)

        if mode == "uncoordinated_strikes":
            strike_rate_total = (
                N * p.base_strike_rate * (1.0 + p.scarcity_amp * (rho ** 2))
                if (N > 1.0 and M > 1e-3)
                else 0.0
            )
            dM = -p.strike_damage_M * strike_rate_total
            dN = births - p.p_kill_per_strike * strike_rate_total - p.starv_rate * overload * N
            dR = p.g_growth * R_civ * max(0.0, 1.0 - 0.5 * overload)
            total_strikes += strike_rate_total * dt

        elif mode == "cooperative_restraint":
            dM = 0.0
            dN = births - p.starv_rate * overload * N
            dR = p.g_growth * R_civ * max(0.0, 1.0 - 0.5 * overload)

        elif mode == "intensive_escape":
            dM = 0.0
            dN = births - p.starv_rate * overload * N
            dR = p.g_growth * R_civ * (1.0 - R_civ / p.R_cap_intensive)

        else:
            raise ValueError(f"Unknown mode: {mode}")

        M = max(0.0, M + dM * dt)
        N = max(0.0, N + dN * dt)
        R_civ = max(0.1, R_civ + dR * dt)

        ts.append(t)
        Ms.append(M)
        Ns.append(N)
        Rs.append(R_civ)
        rhos.append(min(2.0, (N * R_civ) / max(M, 1e-6)))
        cum_strikes.append(total_strikes)

    return {
        "t": ts,
        "M": Ms,
        "N": Ns,
        "R_civ": Rs,
        "rho": rhos,
        "cum_strikes": cum_strikes,
    }


# ---------------------------------------------------------------------------
# 2. 2D Strictly Causal Relativistic Light-Cone Agent-Based Model
# ---------------------------------------------------------------------------

@dataclass
class ABMParams:
    box_size: float = 1000.0            # Galactic disk patch side length (ly)
    c: float = 1.0                      # Speed of light (ly / yr)
    v_strike: float = 0.85              # Relativistic strike velocity (fraction of c)
    v_grab: float = 0.35                # Grabby hegemon expansion speed (fraction of c)
    t_max: float = 2000.0               # Simulation duration (years)
    dt: float = 10.0                    # Macroscopic tick (years)

    n_initial: int = 45                 # Initial civilizations at t = 0
    birth_rate_per_yr: float = 0.015    # Ongoing astrobiological emergence rate

    # Initial strategy mix (C, H, D, S, G)
    init_mix: Tuple[float, float, float, float, float] = (0.25, 0.25, 0.25, 0.25, 0.0)

    # Axiom 2 finite cosmic resource pool (calibrated so scarcity genuinely binds!)
    M_total: float = 480.0
    R_init: float = 1.0
    g_growth: float = 0.0018            # Per-year resource demand growth rate
    commons_damage_frac: float = 0.0005 # Fraction of M_total destroyed on strike IMPACT
    grab_tech_lead: int = 3             # Tech lead of early-mover Grabby Hegemon

    # Detection, strike, and deterrence physics
    nu_C: float = 0.90                  # Active broadcast detectability
    nu_S: float = 0.55                  # Sentinel deterrence-beacon detectability
    nu_H: float = 0.08                  # Stealth Hider leakage detectability
    nu_D: float = 0.08                  # Stealth Hunter passive detectability
    nu_G: float = 0.98                  # Grabby Hegemon detectability (Dyson expansion)

    p_k: float = 0.92                   # First-strike lethality (equal tech)
    xi_flash: float = 0.05              # Strike-flash detectability by 3rd parties
    pi_ret: float = 0.75                # Sentinel dead-man's switch retaliation probability
    pi_star_deter: float = 0.168        # Exact EGT deterrence threshold pi_ret*^{EGT}(0)
    p_miscalc_deter: float = 0.06       # Probability a Hunter miscalculates/probes a deterred Sentinel
    lambda_tech: float = 0.0008         # Poisson tech singularity rate per year
    d_coop_max: float = 120.0           # Local cooperation radius threshold
    seed: int = 42


@dataclass
class Civilization:
    cid: int
    x: float
    y: float
    strategy: str          # 'C', 'H', 'D', 'S', 'G'
    birth_time: float
    alive: bool = True
    death_time: Optional[float] = None
    death_cause: Optional[str] = None
    tech_level: int = 1
    resource_demand: float = 1.0
    expansion_radius: float = 0.0
    known_targets: set = field(default_factory=set)
    struck_targets: set = field(default_factory=set)
    strikes_launched: int = 0
    kills: int = 0


def run_relativistic_abm(p: ABMParams, return_snapshot: bool = False) -> Dict[str, object]:
    """
    Execute a single strictly causal 2D relativistic cosmic sociology simulation.
    Every signal arrival, strike impact, flash arrival, and habitability
    destruction event strictly obeys v <= c (M_current is decremented ONLY upon
    physical STRIKE_IMPACT, never instantaneously at launch).
    """
    rng = random.Random(p.seed)
    assert p.v_strike <= p.c and p.v_grab <= p.c, "Relativistic causality violated!"

    strat_names = ["C", "H", "D", "S", "G"]
    mix_sum = sum(p.init_mix)
    probs = [v / mix_sum for v in p.init_mix]

    def sample_strategy() -> str:
        u = rng.random()
        acc = 0.0
        for name, pr in zip(strat_names, probs):
            acc += pr
            if u <= acc:
                return name
        return strat_names[-1]

    def detect_prob(strat: str) -> float:
        return {"C": p.nu_C, "H": p.nu_H, "D": p.nu_D, "S": p.nu_S, "G": p.nu_G}[strat]

    civs: List[Civilization] = []
    event_q: List[Tuple[float, int, str, float, int, int, Dict[str, float]]] = []
    seq = 0
    causality_checks = 0
    strike_arcs: List[List[float]] = []

    def dist(a: Civilization, b: Civilization) -> float:
        return math.hypot(a.x - b.x, a.y - b.y)

    def push_event(arr_t: float, etype: str, emit_t: float, src: int, dst: int, payload: Dict[str, float]) -> None:
        nonlocal seq
        if arr_t <= p.t_max:
            seq += 1
            heapq.heappush(event_q, (arr_t, seq, etype, emit_t, src, dst, payload))

    def schedule_passive_detections(new_civ: Civilization, now: float) -> None:
        p_new = detect_prob(new_civ.strategy)
        for other in civs:
            if other.cid == new_civ.cid or not other.alive:
                continue
            d = dist(new_civ, other)
            tau = d / p.c
            if rng.random() < p_new:
                push_event(now + tau, "DETECT", now, new_civ.cid, other.cid, {"dist": d})
            p_other = detect_prob(other.strategy)
            if rng.random() < p_other:
                arr = max(now, other.birth_time + tau)
                push_event(arr, "DETECT", other.birth_time, other.cid, new_civ.cid, {"dist": d})

    def spawn_civ(now: float) -> Civilization:
        cid = len(civs)
        strat = sample_strategy()
        c = Civilization(
            cid=cid,
            x=rng.uniform(30.0, p.box_size - 30.0),
            y=rng.uniform(30.0, p.box_size - 30.0),
            strategy=strat,
            birth_time=now,
            tech_level=(1 + p.grab_tech_lead) if strat == "G" else 1,
            resource_demand=p.R_init,
        )
        civs.append(c)
        schedule_passive_detections(c, now)
        return c

    for _ in range(p.n_initial):
        spawn_civ(0.0)

    M_current = p.M_total
    total_strikes_launched = 0
    total_strikes_impacted = 0
    total_kills_strike = 0
    total_kills_retaliation = 0
    total_kills_grab = 0
    total_kills_scarcity = 0

    history_t = []
    history_alive = {s: [] for s in strat_names}
    history_M = []
    history_open_broadcaster_frac = []
    history_total_em_visible_frac = []

    def launch_strike(attacker: Civilization, target: Civilization, now: float, is_retaliation: bool = False) -> None:
        nonlocal total_strikes_launched
        if not attacker.alive or attacker.cid == target.cid:
            return
        if not is_retaliation and target.cid in attacker.struck_targets:
            return
        attacker.struck_targets.add(target.cid)
        attacker.strikes_launched += 1
        total_strikes_launched += 1

        d = dist(attacker, target)
        arr_strike = now + d / p.v_strike
        tech_diff = attacker.tech_level - target.tech_level
        eff_pk = min(0.995, max(0.05, p.p_k + 0.08 * tech_diff))
        if target.strategy == "G" and target.tech_level >= attacker.tech_level + 1:
            eff_pk *= 0.12

        # NOTE: Habitability M_current is NOT decremented here — only upon STRIKE_IMPACT!
        push_event(
            arr_strike,
            "STRIKE_IMPACT",
            now,
            attacker.cid,
            target.cid,
            {"dist": d, "eff_pk": eff_pk, "is_retaliation": 1.0 if is_retaliation else 0.0},
        )
        if return_snapshot and len(strike_arcs) < 48:
            strike_arcs.append([attacker.x, attacker.y, target.x, target.y, 1 if is_retaliation else 0])

        # Third-party strike-flash propagating strictly at speed c
        if p.xi_flash > 0.0:
            for obs in civs:
                if not obs.alive or obs.cid in (attacker.cid, target.cid):
                    continue
                if rng.random() < p.xi_flash:
                    d_obs = dist(attacker, obs)
                    push_event(now + d_obs / p.c, "FLASH_DETECT", now, attacker.cid, obs.cid, {"dist": d_obs})

    n_ticks = int(round(p.t_max / p.dt))
    for tick in range(n_ticks + 1):
        t_now = tick * p.dt

        # 1. Process all relativistic events arriving up to t_now
        while event_q and event_q[0][0] <= t_now:
            arr_t, _, etype, emit_t, src_id, dst_id, payload = heapq.heappop(event_q)
            src = civs[src_id]
            dst = civs[dst_id]

            # Strict relativistic causality invariant check on EVERY event
            d_phys = dist(src, dst)
            assert arr_t - emit_t >= (d_phys / p.c) - 1e-7, (
                f"Causality violation! {etype}: dt={arr_t - emit_t}, d/c={d_phys / p.c}"
            )
            causality_checks += 1

            if etype == "STRIKE_IMPACT":
                # Physical strike arrives at target star system: deplete local habitability NOW!
                total_strikes_impacted += 1
                M_current = max(0.0, M_current - p.M_total * p.commons_damage_frac)
                if not dst.alive:
                    continue
                eff_pk = payload["eff_pk"]
                is_ret = payload["is_retaliation"] > 0.5
                killed = rng.random() < eff_pk
                # Sentinel dead-man's switch triggers upon impact!
                if dst.strategy == "S" and not is_ret and rng.random() < p.pi_ret:
                    launch_strike(dst, src, arr_t, is_retaliation=True)
                if killed:
                    dst.alive = False
                    dst.death_time = arr_t
                    dst.death_cause = "retaliation" if is_ret else "dark_forest_strike"
                    src.kills += 1
                    if is_ret:
                        total_kills_retaliation += 1
                    else:
                        total_kills_strike += 1
                continue

            if not dst.alive:
                continue

            if etype in ("DETECT", "FLASH_DETECT"):
                dst.known_targets.add(src_id)
                if dst.strategy == "D":
                    if src.strategy == "S":
                        # Strategic Hunter checks deterrence threshold with realistic miscalculation/probing
                        deterred = (p.pi_ret >= p.pi_star_deter) and (rng.random() >= p.p_miscalc_deter)
                        if not deterred:
                            launch_strike(dst, src, arr_t, is_retaliation=False)
                    else:
                        launch_strike(dst, src, arr_t, is_retaliation=False)
                elif dst.strategy == "G":
                    if payload["dist"] > p.d_coop_max or src.strategy in ("D", "G"):
                        launch_strike(dst, src, arr_t, is_retaliation=False)

        # 2. Macroscopic tick: births, Axiom 2 growth, Grabby expansion, scarcity attrition
        if tick > 0:
            mean_births = p.birth_rate_per_yr * p.dt * (M_current / max(p.M_total, 1e-9))
            L_exp = math.exp(-mean_births)
            k_birth = 0
            prod = 1.0
            while prod > L_exp:
                k_birth += 1
                prod *= rng.random()
            for _ in range(k_birth - 1):
                spawn_civ(t_now)

            live_civs = [c for c in civs if c.alive]
            for c in live_civs:
                c.resource_demand *= math.exp(p.g_growth * p.dt)
                if rng.random() < 1.0 - math.exp(-p.lambda_tech * p.dt):
                    c.tech_level += 1
                if c.strategy == "G":
                    c.expansion_radius += p.v_grab * p.dt

            # Grabby engulfment check
            grabbies = [c for c in live_civs if c.strategy == "G" and c.alive]
            for g_civ in grabbies:
                for other in live_civs:
                    if not other.alive or other.cid == g_civ.cid:
                        continue
                    if dist(g_civ, other) <= g_civ.expansion_radius:
                        if g_civ.tech_level >= other.tech_level:
                            other.alive = False
                            other.death_time = t_now
                            other.death_cause = "grabby_engulfment"
                            g_civ.kills += 1
                            total_kills_grab += 1

            # Axiom 2 finite cosmic ceiling check (M_current)
            live_civs = [c for c in civs if c.alive]
            total_R = sum(c.resource_demand for c in live_civs)
            if total_R > M_current and live_civs:
                overload_ratio = (total_R - M_current) / max(total_R, 1e-9)
                live_civs.sort(key=lambda c: (c.tech_level, c.resource_demand))
                for c in live_civs:
                    if total_R <= M_current:
                        break
                    if rng.random() < min(0.55, overload_ratio):
                        c.alive = False
                        c.death_time = t_now
                        c.death_cause = "scarcity_attrition"
                        total_R -= c.resource_demand
                        total_kills_scarcity += 1

        # 3. Record observables (honest dual electromagnetic visibility)
        live_now = [c for c in civs if c.alive]
        history_t.append(t_now)
        history_M.append(M_current / p.M_total)
        counts = {s: 0 for s in strat_names}
        for c in live_now:
            counts[c.strategy] += 1
        for s in strat_names:
            history_alive[s].append(counts[s])

        if live_now:
            open_bc = sum(1 for c in live_now if c.strategy in ("C", "G"))
            all_em = sum(1 for c in live_now if c.strategy in ("C", "S", "G"))
            history_open_broadcaster_frac.append(open_bc / len(live_now))
            history_total_em_visible_frac.append(all_em / len(live_now))
        else:
            history_open_broadcaster_frac.append(0.0)
            history_total_em_visible_frac.append(0.0)

    lifespans = [
        (c.death_time if c.death_time is not None else p.t_max) - c.birth_time
        for c in civs
    ]
    live_end = [c for c in civs if c.alive]
    end_counts = {s: sum(1 for c in live_end if c.strategy == s) for s in strat_names}
    survival_by_strat = {}
    for s in strat_names:
        all_s = [c for c in civs if c.strategy == s]
        alive_s = [c for c in all_s if c.alive]
        survival_by_strat[s] = (len(alive_s) / len(all_s)) if all_s else 0.0

    out: Dict[str, object] = {
        "total_civs_spawned": len(civs),
        "total_alive_end": len(live_end),
        "end_counts": end_counts,
        "survival_rate_by_strat": survival_by_strat,
        "mean_lifespan": sum(lifespans) / max(1, len(lifespans)),
        "final_M_fraction": M_current / p.M_total,
        "final_open_broadcaster_frac": history_open_broadcaster_frac[-1],
        "final_total_em_visible_frac": history_total_em_visible_frac[-1],
        "total_strikes": total_strikes_launched,
        "total_strikes_impacted": total_strikes_impacted,
        "kills_strike": total_kills_strike,
        "kills_retaliation": total_kills_retaliation,
        "kills_grab": total_kills_grab,
        "kills_scarcity": total_kills_scarcity,
        "causality_checks_passed": causality_checks,
        "history_t": history_t,
        "history_alive": history_alive,
        "history_M": history_M,
        "history_open_broadcaster_frac": history_open_broadcaster_frac,
        "history_total_em_visible_frac": history_total_em_visible_frac,
    }

    if return_snapshot:
        out["snapshot"] = {
            "box_size": p.box_size,
            "t_end": p.t_max,
            "causality_checks": causality_checks,
            "agents": [
                {
                    "x": c.x, "y": c.y, "strategy": c.strategy,
                    "alive": c.alive, "radius": c.expansion_radius,
                    "cause": c.death_cause or "alive",
                }
                for c in civs
            ],
            "strike_arcs": strike_arcs,
        }
    return out


def run_abm_ensemble(p: ABMParams, n_runs: int = 30) -> Dict[str, object]:
    """Run Monte Carlo ensemble of strictly causal relativistic ABM realizations."""
    runs = [
        run_relativistic_abm(ABMParams(**{**p.__dict__, "seed": p.seed + k * 97}))
        for k in range(n_runs)
    ]
    strat_names = ["C", "H", "D", "S", "G"]
    surv_mean, surv_se = {}, {}
    for s in strat_names:
        vals = [r["survival_rate_by_strat"][s] for r in runs]
        m = sum(vals) / n_runs
        var = sum((v - m) ** 2 for v in vals) / max(1, n_runs - 1)
        surv_mean[s] = m
        surv_se[s] = math.sqrt(var / n_runs)

    return {
        "n_runs": n_runs,
        "avg_alive_end": sum(r["total_alive_end"] for r in runs) / n_runs,
        "avg_lifespan": sum(r["mean_lifespan"] for r in runs) / n_runs,
        "avg_final_M_fraction": sum(r["final_M_fraction"] for r in runs) / n_runs,
        "avg_open_broadcaster_frac": sum(r["final_open_broadcaster_frac"] for r in runs) / n_runs,
        "avg_total_em_visible_frac": sum(r["final_total_em_visible_frac"] for r in runs) / n_runs,
        "avg_strikes": sum(r["total_strikes"] for r in runs) / n_runs,
        "avg_scarcity_kills": sum(r["kills_scarcity"] for r in runs) / n_runs,
        "avg_ret_kills": sum(r["kills_retaliation"] for r in runs) / n_runs,
        "total_causality_checks": sum(r["causality_checks_passed"] for r in runs),
        "surv_mean": surv_mean,
        "surv_se": surv_se,
    }


if __name__ == "__main__":
    print("=== Reduced-Form Weaponized Commons (Unified Birth Law) ===")
    cp = CommonsParams()
    for mode in ["uncoordinated_strikes", "cooperative_restraint", "intensive_escape"]:
        out = simulate_weaponized_commons(cp, mode=mode)
        print(f"  {mode:24s} -> final M={out['M'][-1]:6.1f}, N={out['N'][-1]:5.2f}, strikes={out['cum_strikes'][-1]:5.1f}")

    print("\n=== Relativistic Light-Cone ABM Verification (N=15 preview) ===")
    scenarios = {
        "1. Dark Forest": ABMParams(xi_flash=0.01, pi_ret=0.05, commons_damage_frac=0.0005),
        "2. Quiet Forest": ABMParams(xi_flash=0.65, pi_ret=0.05, commons_damage_frac=0.0005),
        "3. Cosmic MAD": ABMParams(xi_flash=0.01, pi_ret=0.85, commons_damage_frac=0.0005),
        "4. Grabby Hegemony": ABMParams(
            xi_flash=0.03, pi_ret=0.70, commons_damage_frac=0.0005,
            init_mix=(0.22, 0.25, 0.25, 0.22, 0.06), grab_tech_lead=3
        ),
        "5. Weaponized Commons": ABMParams(xi_flash=0.02, pi_ret=0.05, commons_damage_frac=0.007),
    }
    for name, params in scenarios.items():
        ens = run_abm_ensemble(params, n_runs=15)
        surv_str = ", ".join(f"{k}:{100*v:.1f}%" for k, v in ens["surv_mean"].items())
        print(
            f"  [{name:20s}] alive={ens['avg_alive_end']:4.1f}, M={ens['avg_final_M_fraction']:.2f}, "
            f"open(C+G)={100*ens['avg_open_broadcaster_frac']:4.1f}%, allEM(C+S+G)={100*ens['avg_total_em_visible_frac']:4.1f}%, "
            f"scarc_k={ens['avg_scarcity_kills']:4.1f}, ret_k={ens['avg_ret_kills']:3.1f}"
        )
        print(f"      surv: {surv_str}")
