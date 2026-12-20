#!/usr/bin/env python3
"""Does the chessboard form save walkers? A bounded test, including a many-particle case.

Question. README reports that the chessboard rule needs roughly ten times fewer walkers than the
four-plane rule for the same fringe contrast. Is that a property of the chessboard, and does it
carry over to many interacting-free particles (hard-core bosons hopping on a 4 x 4 torus), where
walker methods are actually used?

Part 1 repeats the double slit with four rules so that one thing changes at a time.
Part 2 builds the configuration graph of n hard-core bosons, checks that it is two-colourable,
and runs the same signed-walker rule with one number per configuration (chessboard) and with
two numbers per configuration (real and imaginary part everywhere).

Everything is seeded. No timestamps are written, so a re-run reproduces the saved files.

    python experiments/manybody-chessboard.py            # about 20 minutes
    python experiments/manybody-chessboard.py --quick    # fewer sizes and seeds, about 5 minutes
"""
import argparse
import itertools
import json
import os
import sys

import numpy as np
import scipy.sparse as sp
import scipy.sparse.linalg as spla

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "video", "double_slit"))
import chessboard  # noqa: E402
import signed  # noqa: E402
import sim  # noqa: E402

RESULTS = os.path.join(ROOT, "experiments", "results")
CHECKS = []


def check(name, ok, detail):
    CHECKS.append(dict(name=name, passed=bool(ok), detail=detail))
    print(f"[{'PASS' if ok else 'FAIL'}] {name}\n       {detail}", flush=True)


# ====================================================================== Part 1: the double slit
NX, NY, SX = sim.NX, sim.NY, sim.SCREEN_X
PAIRS, ABSORB, WHITE = signed.PAIRS, signed.ABSORB, chessboard.WHITE


def two_field(n_walkers, projected, t_end=140.0, dt=0.1, seed=3):
    """d(psi)/dt = i A psi with a real and an imaginary count on EVERY cell and no degree term.
    Births are drawn exactly as in chessboard.py. projected=True starts from the chessboard's
    own initial state (real part on white cells, imaginary part on black cells)."""
    exact = n_walkers is None
    rng = np.random.default_rng(seed)
    psi = chessboard.packet()
    u0, v0 = psi.real.copy(), psi.imag.copy()
    if projected:
        u0, v0 = np.where(WHITE, u0, 0.0), np.where(WHITE, 0.0, v0)
    scale = 1.0 if exact else n_walkers / (np.abs(u0).sum() + np.abs(v0).sum())
    conv = (lambda z: z.copy()) if exact else (lambda z: np.rint(z * scale).astype(np.int64))
    u, v = conv(u0), conv(v0)
    keep = np.exp(-ABSORB * dt)

    def born(f):
        if exact:
            return chessboard.nb_sum(f) * dt
        mag, sgn = np.abs(f), np.sign(f)
        return sum(np.roll(sgn, sh, axis=ax) * rng.poisson(np.where(op, np.roll(mag, sh, axis=ax), 0) * dt)
                   for ax, sh, op in PAIRS)

    die = (lambda f: f * keep) if exact else (lambda f: np.sign(f) * rng.binomial(np.abs(f), keep))
    screen, wrong = np.zeros(NY), 0.0
    for _ in range(int(round(t_end / dt))):
        u = u - born(v)
        v = v + born(u)
        u, v = die(u), die(v)
        inten = (u.astype(float) ** 2 + v.astype(float) ** 2) / scale**2
        screen += (inten[SX] + inten[SX - 1]) * dt
        wrong = max(wrong, float(np.abs(u[~WHITE]).sum() + np.abs(v[WHITE]).sum()))
    return screen, wrong


def four_plane(n_walkers, seed=3):
    """The repository's four-plane rule (signed.py): d(psi)/dt = -i L psi, degree term bred as walkers."""
    r = signed.run(n_walkers, seed=seed)
    return r["amap"][SX] + r["amap"][SX - 1], 0.0     # same two-column screen as the other rules


RULES = {
    "chessboard": lambda n, seed: (chessboard.run(n, seed=seed)["screen"], 0.0),
    "two_field_same_state": lambda n, seed: two_field(n, True, seed=seed),
    "two_field_full_packet": lambda n, seed: two_field(n, False, seed=seed),
    "four_plane_degree_term": four_plane,
}
RULE_TEXT = {
    "chessboard": "Chessboard: one signed count per cell",
    "two_field_same_state": "Two counts per cell, same initial state as the chessboard, no degree term",
    "two_field_full_packet": "Two counts per cell, full complex packet, no degree term",
    "four_plane_degree_term": "Four-plane rule as in signed.py: full packet, degree term bred as walkers",
}


def tv(screen, ref):
    return 0.5 * float(np.abs(screen / screen.sum() - ref / ref.sum()).sum())


def part1(sizes, seeds, equal_seeds):
    limits = {k: f(None, 3)[0] for k, f in RULES.items()}
    out = dict(sizes=sizes, seeds=seeds, limitContrast={k: signed.contrast(v) for k, v in limits.items()}, rules={})
    for name, f in RULES.items():
        rows = []
        for n in sizes:
            cs, es, wrong = [], [], 0.0
            for seed in seeds:
                screen, w = f(int(n), seed)
                cs.append(signed.contrast(screen))
                es.append(tv(screen, limits[name]))
                wrong = max(wrong, w)
            rows.append(dict(walkers=n, contrastMean=float(np.mean(cs)), contrastValues=cs,
                             screenTVMean=float(np.mean(es)), screenTVValues=es, wrongSectorWalkers=wrong))
            print(f"  {name:24s} N={n:.0e}  contrast {np.mean(cs):.3f}  screen TV {np.mean(es):.4f}", flush=True)
        out["rules"][name] = rows

    # Walkers the chessboard would need for the same screen error (log-log interpolation).
    ref = out["rules"]["chessboard"]
    ln, le = np.log([r["walkers"] for r in ref]), np.log([r["screenTVMean"] for r in ref])
    for name, rows in out["rules"].items():
        for r in rows:
            e = np.log(r["screenTVMean"])
            inside = le.min() <= e <= le.max()
            r["walkersPerChessboardWalker"] = float(r["walkers"] / np.exp(np.interp(-e, -le, ln))) if inside else None

    same = out["rules"]["two_field_same_state"]
    check("double slit: two counts per cell on the chessboard's state never fill the other half",
          all(r["wrongSectorWalkers"] == 0 for r in same),
          "largest walker count on real-black or imaginary-white cells: "
          f"{max(r['wrongSectorWalkers'] for r in same):.0f}")

    # The two rules use different random streams, so equality is tested statistically (Welch t).
    n_eq, stats = 1e7, {}
    for name in ("chessboard", "two_field_same_state"):
        screens = [RULES[name](int(n_eq), seed)[0] for seed in equal_seeds]
        stats[name] = dict(contrast=[signed.contrast(x) for x in screens], screenTV=[tv(x, limits[name]) for x in screens])
    t = {}
    for key in ("contrast", "screenTV"):
        a, b = (np.array(stats[k][key]) for k in ("chessboard", "two_field_same_state"))
        t[key] = float((a.mean() - b.mean()) / np.sqrt(a.var(ddof=1) / len(a) + b.var(ddof=1) / len(b)))
    out["sameStateTest"] = dict(walkers=n_eq, seeds=list(equal_seeds), values=stats, welchT=t)
    check("double slit: same state and same walkers give the same screen with one or two counts per cell",
          all(abs(x) < 3 for x in t.values()),
          f"{len(equal_seeds)} seeds at N = {n_eq:.0e}: contrast "
          + " vs ".join(f"{np.mean(stats[k]['contrast']):.3f}" for k in stats) + f" (Welch t = {t['contrast']:+.2f}), screen TV "
          + " vs ".join(f"{np.mean(stats[k]['screenTV']):.4f}" for k in stats) + f" (t = {t['screenTV']:+.2f}); pass if |t| < 3")
    return out


# ====================================================================== Part 2: many particles
LX = LY = 4


def site(x, y):
    return (x % LX) * LY + (y % LY)


BONDS = ([(site(x, y), site(x + 1, y)) for x in range(LX) for y in range(LY)]
         + [(site(x, y), site(x, y + 1)) for x in range(LX) for y in range(LY)])
WHITE_SITES = [site(x, y) for x in range(LX) for y in range(LY) if (x + y) % 2 == 0]
WHITE_MASK = sum(1 << s for s in WHITE_SITES)


def configuration_graph(n):
    """All ways to place n hard-core bosons on the 4 x 4 torus; an edge is one nearest-neighbour hop."""
    masks = [sum(1 << s for s in c) for c in itertools.combinations(range(LX * LY), n)]
    index = {m: i for i, m in enumerate(masks)}
    src, dst = [], []
    for i, m in enumerate(masks):
        for a, b in BONDS:
            if ((m >> a) & 1) != ((m >> b) & 1):
                src.append(i)
                dst.append(index[m ^ (1 << a) ^ (1 << b)])
    start = index[sum(1 << s for s in WHITE_SITES[:n])]       # all particles on white sites
    on_white = np.array([bin(m & WHITE_MASK).count("1") for m in masks])
    parity = (on_white + on_white[start]) % 2                 # 0 = same colour as the start configuration
    pairs = np.array([sum(((m >> a) & 1) & ((m >> b) & 1) for a, b in BONDS) for m in masks])
    return dict(dim=len(masks), src=np.array(src), dst=np.array(dst), parity=parity, pairs=pairs, start=start)


def walk(g, scale, t_end, dt, seed, mode, checkpoints=()):
    """d(psi)/dt = i A psi on the configuration graph, J = 1.
    mode 'chess': one signed count per configuration (real on the start's colour, imaginary on the other).
    mode 'complex': a real and an imaginary signed count on every configuration.
    scale=None is the many-walker limit (real numbers instead of counts)."""
    exact = scale is None
    rng = np.random.default_rng(seed)
    dim, src, dst = g["dim"], g["src"], g["dst"]
    to_even, to_odd = g["parity"][dst] == 0, g["parity"][dst] == 1

    def born(f, sel=None):
        s, d = (src, dst) if sel is None else (src[sel], dst[sel])
        w = f[s] * dt if exact else np.sign(f[s]) * rng.poisson(np.abs(f[s]) * dt)
        return np.bincount(d, weights=w, minlength=dim)

    u, v = np.zeros(dim), np.zeros(dim)
    u[g["start"]] = 1.0 if exact else scale
    peak, snaps = 0.0, {}
    marks = {int(round(t / dt)): t for t in checkpoints}
    for n in range(1, int(round(t_end / dt)) + 1):
        if mode == "chess":
            u = u - born(u, to_even)
            u = u + born(u, to_odd)
        else:
            u = u - born(v)
            v = v + born(u)
        peak = max(peak, float(np.abs(u).sum() + np.abs(v).sum()))
        if n in marks:
            snaps[marks[n]] = (u.copy(), v.copy())
    return dict(u=u, v=v, peak=peak, snaps=snaps)


def fidelity(f, ref):
    return float((f @ ref) ** 2 / ((f @ f) * (ref @ ref))) if (f @ f) > 0 else 0.0


def part2(particles, scales, seeds, t_end=2.0, dt=0.005):
    out = dict(lattice="4 x 4 torus, hard-core bosons, nearest-neighbour hopping, J = 1",
               tEnd=t_end, dt=dt, scales=scales, seeds=seeds, sizes=[])
    times = (0.5, 1.0, 1.5, 2.0)
    for n in particles:
        g = configuration_graph(n)
        dim = g["dim"]
        bip = bool((g["parity"][g["src"]] != g["parity"][g["dst"]]).all())
        A = sp.csr_matrix((np.ones(len(g["src"])), (g["dst"], g["src"])), shape=(dim, dim))
        psi0 = np.zeros(dim, complex)
        psi0[g["start"]] = 1
        ref = spla.expm_multiply(1j * A * t_end, psi0)
        errs = []
        for step in (dt, dt / 2):
            phi = walk(g, None, t_end, step, 0, "chess")["u"]
            errs.append(float(np.linalg.norm(np.where(g["parity"] == 0, phi, 1j * phi) - ref)))
        limit = walk(g, None, t_end, dt, 0, "chess", times)
        rows, identical, wrong = [], True, 0.0
        for scale in scales:
            fs, peaks, by_time = [], [], {t: [] for t in times}
            for seed in seeds:
                r = walk(g, scale, t_end, dt, seed, "chess", times)
                fs.append(fidelity(r["u"], limit["u"]))
                peaks.append(r["peak"])
                for t in times:
                    by_time[t].append(fidelity(r["snaps"][t][0], limit["snaps"][t][0]))
                if seed == seeds[0]:                       # same seed with two counts per configuration
                    c = walk(g, scale, t_end, dt, seed, "complex")
                    wrong = max(wrong, float(np.abs(c["u"][g["parity"] == 1]).sum()
                                             + np.abs(c["v"][g["parity"] == 0]).sum()))
                    identical &= bool(np.array_equal(c["u"] + c["v"], r["u"]) and c["peak"] == r["peak"])
            rows.append(dict(startWalkers=scale, fidelityMean=float(np.mean(fs)), fidelityValues=fs,
                             peakWalkers=float(np.mean(peaks)), peakWalkersPerConfiguration=float(np.mean(peaks)) / dim,
                             fidelityByTime={str(t): float(np.mean(x)) for t, x in by_time.items()}))
        f = np.array([r["fidelityMean"] for r in rows])
        need = None
        if f.min() < 0.9 <= f.max():
            i = int(np.argmax(f >= 0.9))
            w = (0.9 - f[i - 1]) / (f[i] - f[i - 1])
            need = float(np.exp((1 - w) * np.log(rows[i - 1]["peakWalkers"]) + w * np.log(rows[i]["peakWalkers"])))
        # interaction: V * (occupied nearest-neighbour pairs) is diagonal and mixes the two halves
        leak = {}
        for V in (0.0, 0.5, 1.0, 2.0):
            H = -A + sp.diags(V * g["pairs"].astype(float))
            psi = spla.expm_multiply(-1j * H * t_end, psi0)
            leak[str(V)] = float((np.where(g["parity"] == 0, psi.imag, psi.real) ** 2).sum())
        out["sizes"].append(dict(
            particles=n, configurations=dim, hops=int(len(g["src"])), bipartite=bip,
            startDegree=int((g["src"] == g["start"]).sum()),
            limitVsMatrixExponentialL2=errs, exactL1Norm=float(np.abs(ref).sum()), sqrtConfigurations=float(np.sqrt(dim)),
            complexRunBitIdentical=identical, complexRunWrongSectorWalkers=wrong, runs=rows,
            peakWalkersForFidelity90=need, peakWalkersForFidelity90PerConfiguration=None if need is None else need / dim,
            probabilityOutsideChessboardAtTEndByInteraction=leak))
        print(f"  n={n}: {dim} configurations, peak walkers for fidelity 0.9: "
              f"{'outside tested range' if need is None else f'{need:.3g} = {need / dim:.0f} per configuration'}", flush=True)

    S = out["sizes"]
    check("many particles: every hop joins an even and an odd configuration", all(s["bipartite"] for s in S),
          "parity of the number of particles on white sites, n = " + ", ".join(str(s["particles"]) for s in S))
    check("many particles: the chessboard rule converges to exp(iAt) at first order in dt",
          all(s["limitVsMatrixExponentialL2"][1] < 0.6 * s["limitVsMatrixExponentialL2"][0] < 0.012 for s in S),
          "L2 error at dt, dt/2: " + "; ".join(f"n={s['particles']}: {s['limitVsMatrixExponentialL2'][0]:.4f}, "
                                               f"{s['limitVsMatrixExponentialL2'][1]:.4f}" for s in S))
    check("many particles: two counts per configuration give the bit-identical run",
          all(s["complexRunBitIdentical"] and s["complexRunWrongSectorWalkers"] == 0 for s in S),
          "same seed; the second count stays exactly zero on every configuration, so no random number is ever drawn for it")
    check("many particles: with no interaction the exact state stays on the chessboard; with interaction it leaves",
          all(s["probabilityOutsideChessboardAtTEndByInteraction"]["0.0"] < 1e-20 for s in S)
          and all(s["probabilityOutsideChessboardAtTEndByInteraction"]["1.0"] > 1e-3 for s in S if s["particles"] >= 2),
          "probability outside at V = 1: " + ", ".join(
              f"n={s['particles']}: {s['probabilityOutsideChessboardAtTEndByInteraction']['1.0']:.3f}" for s in S))
    return out


# ====================================================================== report
def report(p1, p2):
    L = ["# Does the chessboard form save walkers?", "",
         "Produced by `python experiments/manybody-chessboard.py`. Seeded; a re-run reproduces this file.", "",
         "## Answer", "",
         "No. For a given state and a given rule, one signed count per cell and two signed counts per cell are",
         "the same walker algorithm: the second count stays exactly zero. The README's \"roughly ten times fewer",
         "walkers\" compared rules that differ in two other ways. Measured by screen error the gap is about five:",
         "up to two because the chessboard run starts from half of the packet's components, and the rest because",
         "the four-plane rule breeds the degree term as walkers.", "",
         "## Part 1. The double slit, one change at a time", "",
         f"Grid, wall, packet and absorber as in `video/double_slit`. {len(p1['seeds'])} seeds per entry. The screen is the",
         "time-integrated intensity on the two columns the chessboard uses. Screen TV is half the summed",
         "absolute difference between the normalised screen and the same rule's many-walker limit.", "",
         "| Rule | " + " | ".join(f"N = {n:.0e}" for n in p1["sizes"]) + " |",
         "|---|" + "---:|" * len(p1["sizes"])]
    for name, rows in p1["rules"].items():
        L.append(f"| {RULE_TEXT[name]}: contrast | " + " | ".join(f"{r['contrastMean']:.3f}" for r in rows) + " |")
        L.append("| … screen TV | " + " | ".join(f"{r['screenTVMean']:.4f}" for r in rows) + " |")
    L += ["", "Walkers needed per chessboard walker for the same screen TV (log-log interpolation on the chessboard row;",
          "a dash means outside the chessboard's measured range):", "",
          "| Rule | " + " | ".join(f"N = {n:.0e}" for n in p1["sizes"]) + " |", "|---|" + "---:|" * len(p1["sizes"])]
    for name, rows in p1["rules"].items():
        if name != "chessboard":
            L.append(f"| {RULE_TEXT[name]} | " + " | ".join(
                "–" if r["walkersPerChessboardWalker"] is None else f"{r['walkersPerChessboardWalker']:.1f}" for r in rows) + " |")
    L += ["", "Reading:", "",
          "- Same state, no degree term: two counts per cell need as many walkers as the chessboard. The counts for",
          "  the real part on black cells and the imaginary part on white cells stay at zero throughout.",
          "- The full complex packet is two independent chessboards, each holding about half the walkers.",
          "  The chessboard run simulates one of them, a different state with half the components.",
          "- The remaining factor is the degree term. `signed.py` breeds `-i deg psi` as walkers, although away from",
          "  the wall it only turns the phase of every cell at the same rate. The chessboard rule leaves that term out.",
          "- The ratios are noisy where the contrast is close to its limit; each entry is a mean over few seeds.", "",
          "## Part 2. Hard-core bosons on a 4 x 4 torus", "",
          "Configurations of n particles are the cells; one nearest-neighbour hop is an edge. Colour a configuration",
          "by the parity of the number of particles on white sites. Every hop changes that parity, so the",
          "configuration graph is two-colourable and the chessboard rule applies unchanged. The start is one",
          f"configuration with all particles on white sites. Evolution to t = {p2['tEnd']} with dt = {p2['dt']}.",
          "Fidelity is the squared overlap with the many-walker limit of the same rule.", "",
          "| Particles | Configurations | Peak walkers for fidelity 0.9 | Per configuration | Two counts bit-identical |",
          "|---:|---:|---:|---:|---|"]
    for s in p2["sizes"]:
        need = s["peakWalkersForFidelity90"]
        L.append(f"| {s['particles']} | {s['configurations']:,} | " + ("outside tested range | – | " if need is None else
                 f"{need:,.0f} | {need / s['configurations']:.0f} | ") + ("yes" if s["complexRunBitIdentical"] else "NO") + " |")
    big = p2["sizes"][-1]
    L += ["", f"Fidelity over time for {big['particles']} particles ({big['configurations']:,} configurations):", "",
          "| Walkers at the start | Peak walkers | " + " | ".join(f"t = {t}" for t in big["runs"][0]["fidelityByTime"]) + " |",
          "|---:|---:|" + "---:|" * len(big["runs"][0]["fidelityByTime"])]
    for r in big["runs"]:
        L.append(f"| {r['startWalkers']:,.0f} | {r['peakWalkers']:,.0f} | "
                 + " | ".join(f"{x:.3f}" for x in r["fidelityByTime"].values()) + " |")
    L += ["", "Probability outside the chessboard half at the end time when a nearest-neighbour interaction V is added",
          "(exact matrix exponential, no walkers):", "",
          "| Particles | " + " | ".join(f"V = {v}" for v in big["probabilityOutsideChessboardAtTEndByInteraction"]) + " |",
          "|---:|" + "---:|" * len(big["probabilityOutsideChessboardAtTEndByInteraction"])]
    for s in p2["sizes"]:
        L.append(f"| {s['particles']} | " + " | ".join(f"{x:.3f}" for x in s["probabilityOutsideChessboardAtTEndByInteraction"].values()) + " |")
    L += ["", "Reading:", "",
          "- With the same seed the two-count run equals the chessboard run bit for bit. A walker rule that follows",
          "  the graph already stays on the chessboard half; there is nothing left to save except empty array slots.",
          "- In every tested size the walkers needed for fidelity 0.9 exceed the number of configurations many times",
          "  over. Storing one number per configuration is cheaper than the walkers. This is the sign problem in small.",
          "- An interaction between particles is diagonal, as the potential is in the 3-D lab, and moves the state",
          "  off the chessboard half. The interacting case is the one where walker methods are needed.", "",
          "## Checks", ""]
    L += [f"- {'PASS' if c['passed'] else 'FAIL'}: {c['name']}. {c['detail']}" for c in CHECKS]
    L += ["", "## Scope", "",
          "- One lattice, one start configuration, one end time, hopping only. No ground states, no initiator or",
          "  importance-sampling techniques, no fermions. The walker counts are not a statement about tuned",
          "  quantum Monte Carlo codes.",
          "- Fidelity is measured against the same rule's deterministic limit, so it isolates walker noise from the",
          "  time-step error, which is checked separately against the matrix exponential.",
          "- The equivalence of one and two counts per cell is exact by construction; the experiments confirm the",
          "  implementation, they are not needed for the argument.", ""]
    return "\n".join(L)


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--quick", action="store_true")
    args = ap.parse_args()
    if args.quick:
        sizes, seeds1, equal, particles, scales, seeds2 = [1e7, 3e7], [3], range(10, 14), [2, 4, 6], [1e2, 1e3, 1e4, 1e5, 1e6], [0]
    else:
        sizes, seeds1, equal = [3e6, 1e7, 3e7, 1e8], [3, 4], range(10, 18)
        particles, scales, seeds2 = [2, 3, 4, 5, 6, 7, 8], [1e2, 3e2, 1e3, 3e3, 1e4, 3e4, 1e5, 3e5, 1e6], [0, 1]
    print("Part 1: double slit", flush=True)
    p1 = part1(sizes, seeds1, equal)
    print("Part 2: hard-core bosons", flush=True)
    p2 = part2(particles, scales, seeds2)
    ok = all(c["passed"] for c in CHECKS)
    if not args.quick:
        os.makedirs(RESULTS, exist_ok=True)
        with open(os.path.join(RESULTS, "manybody-chessboard.json"), "w") as fh:
            json.dump(dict(doubleSlit=p1, manyParticles=p2, checks=CHECKS), fh, indent=1)
        with open(os.path.join(RESULTS, "manybody-chessboard.md"), "w") as fh:
            fh.write(report(p1, p2))
        print("Saved experiments/results/manybody-chessboard.json and .md")
    print(f"{sum(c['passed'] for c in CHECKS)}/{len(CHECKS)} checks passed")
    sys.exit(0 if ok else 1)
