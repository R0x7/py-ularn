# Model (not a game): fewest turns per dead-throne level when the next draws are known (by rewinding).
# sit = 1 draw (k=rnd(101): <5 raise, <25 teleport, else nothing), a raise then eats 3 more draws (HP/spell rolls);
# burn = 1 turn that eats 2 (pro/hel/lit/cbl) or 3 (mle/sle) draws.  Teleport sits are forbidden.
import random
def run(seed, burns, levels=99, H=400):
    r = random.Random(seed); turns = sits = casts = 0
    for _ in range(levels):
        ks = [r.getrandbits(31) % 101 + 1 for _ in range(H)]
        INF = 10**9
        best = [INF] * (H + 4)   # best[i] = min turns to finish this level from offset i
        for i in range(H - 1, -1, -1):
            k = ks[i]
            b = INF
            if k < 5: b = 1
            elif k >= 25: b = 1 + best[i + 1]
            for d in burns: b = min(b, 1 + best[i + d])
            best[i] = b
        # walk to count sits/casts
        i = 0
        while True:
            k = ks[i]; turns += 1
            if k < 5 and best[i] == 1: sits += 1; break
            if k >= 25 and best[i] == 1 + best[i + 1]: sits += 1; i += 1; continue
            d = next(d for d in burns if best[i] == 1 + best[i + d]); casts += 1; i += d
    return turns, sits, casts
for burns in ((), (2,), (3,), (2, 3)):
    if not burns:
        # no burner: cannot avoid teleports; just report raw expectation
        print("no burner: expected sits", round(99 / (4 / 101)), "of which teleports", round(99 / (4 / 101) * 20 / 101)); continue
    res = [run(s, burns) for s in range(20)]
    print("burns", burns, "mean turns to level 100: %.0f  sits %.0f  casts %.0f" % tuple(sum(x[i] for x in res) / len(res) for i in range(3)))
