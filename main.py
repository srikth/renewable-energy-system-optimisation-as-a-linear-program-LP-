
import numpy as np
import matplotlib.pyplot as plt
from scipy.optimize import linprog
from scipy.sparse import lil_matrix

# ---- Synthetic one-week hourly inputs --------------------------------------------
T = 168
rng = np.random.default_rng(1)
hour = np.arange(T) % 24
day = np.arange(T) // 24
demand = 100 + 25 * np.sin(2 * np.pi * (hour - 9) / 24) + rng.normal(0, 2, T)          # MW
cloud = rng.uniform(0.4, 1.0, T // 24 + 1)[day]
solar_cf = np.clip(np.sin(np.pi * (hour - 6) / 12), 0, None) * cloud
wind_cf = np.empty(T)
wind_cf[0] = 0.4
for t in range(1, T):                                                                   # persistent wind
    wind_cf[t] = np.clip(0.9 * wind_cf[t - 1] + 0.1 * 0.35 + rng.normal(0, 0.08), 0.02, 0.95)

# ---- Illustrative costs ------------------------------------------------------------
COST = dict(solar=55_000, wind=110_000, gas=60_000, battery=20_000)   # EUR per MW (or MWh) per year
GAS_FUEL = 80.0                                                        # EUR per MWh of gas output
ETA = 0.92                                                             # battery one-way efficiency
frac = T / 8760.0                                                      # share of a year modelled

# ---- Variable layout: [cap_s, cap_w, cap_g, E_b] + per hour [s, w, g, ch, dis, soc] --
NV = 4 + 6 * T
def idx(name, t):
    return 4 + 6 * t + ["s", "w", "g", "ch", "dis", "soc"].index(name)


def solve(gas_share):
    c = np.zeros(NV)
    c[:4] = [COST["solar"] * frac, COST["wind"] * frac, COST["gas"] * frac, COST["battery"] * frac]
    for t in range(T):
        c[idx("g", t)] = GAS_FUEL

    # Equalities: demand balance and battery energy balance (cyclic over the week)
    Aeq, beq = lil_matrix((2 * T, NV)), np.zeros(2 * T)
    for t in range(T):
        for name, sign in [("s", 1), ("w", 1), ("g", 1), ("dis", 1), ("ch", -1)]:
            Aeq[t, idx(name, t)] = sign
        beq[t] = demand[t]
        nxt = (t + 1) % T
        Aeq[T + t, idx("soc", nxt)] = 1
        Aeq[T + t, idx("soc", t)] = -1
        Aeq[T + t, idx("ch", t)] = -ETA
        Aeq[T + t, idx("dis", t)] = 1 / ETA

    # Inequalities: availability, capacity, battery limits, gas share
    rows = 6 * T + 1
    A, b = lil_matrix((rows, NV)), np.zeros(rows)
    r = 0
    for t in range(T):
        A[r, idx("s", t)], A[r, 0] = 1, -solar_cf[t]; r += 1
        A[r, idx("w", t)], A[r, 1] = 1, -wind_cf[t]; r += 1
        A[r, idx("g", t)], A[r, 2] = 1, -1; r += 1
        A[r, idx("ch", t)], A[r, 3] = 1, -0.25; r += 1      # battery power = energy / 4 h
        A[r, idx("dis", t)], A[r, 3] = 1, -0.25; r += 1
        A[r, idx("soc", t)], A[r, 3] = 1, -1; r += 1
    for t in range(T):
        A[r, idx("g", t)] = 1
    b[r] = gas_share * demand.sum()

    res = linprog(c, A_ub=A.tocsr(), b_ub=b, A_eq=Aeq.tocsr(), b_eq=beq,
                  bounds=(0, None), method="highs")
    if not res.success:
        return None
    x = res.x
    gas_energy = sum(x[idx("g", t)] for t in range(T))
    return dict(cost_per_mwh=res.fun / demand.sum(), solar=x[0], wind=x[1], gas=x[2],
                battery=x[3], gas_share=gas_energy / demand.sum())


print(f"{'gas limit':>9} {'gas used':>8} {'EUR/MWh':>8} {'solar MW':>9} {'wind MW':>8} {'gas MW':>7} {'battery MWh':>11}")
shares, costs = [], []
for share in [1.0, 0.1, 0.05, 0.02, 0.0]:
    r = solve(share)
    if r is None:
        print(f"{share:>9.0%}  infeasible")
        continue
    shares.append(share * 100)
    costs.append(r["cost_per_mwh"])
    print(f"{share:>9.0%} {r['gas_share']:>8.1%} {r['cost_per_mwh']:8.1f} {r['solar']:9.0f} {r['wind']:8.0f} "
          f"{r['gas']:7.0f} {r['battery']:11.0f}")

plt.figure(figsize=(6, 4))
plt.plot(shares, costs, "o-")
plt.gca().invert_xaxis()
plt.xlabel("Maximum gas share of demand (%)")
plt.ylabel("System cost (EUR/MWh)")
plt.title("Cost of decarbonising (illustrative inputs)")
plt.tight_layout()
plt.savefig("energy_cost_curve.png", dpi=150)
print("Saved energy_cost_curve.png")
