import matplotlib.pyplot as plt
import numpy as np

LEVELS = ["Producers", "Primary", "Secondary", "Tertiary"]

def simulate(start_energy):
    rows, e = [], start_energy
    for i, lvl in enumerate(LEVELS):
        nxt = e * 0.1 if i < 3 else 0.0
        lost = e * 0.9 if i < 3 else e
        rows.append((lvl, e, nxt, lost))
        e = nxt
    return rows

def show_table(name, rows):
    print(f"\n--- {name} (kcal/m^2/yr) ---")
    print(f"{'Level':<12} {'Available':>10} {'Next (10%)':>12} {'Lost':>10}")
    for lvl, av, nxt, lost in rows:
        print(f"{lvl:<12} {av:>10.2f} {nxt:>12.2f} {lost:>10.2f}")

f_start = float(input("Forest producer energy (kcal/m^2/yr): ") or 20000)
g_start = float(input("Grassland producer energy (kcal/m^2/yr): ") or 8000)

forest, grass = simulate(f_start), simulate(g_start)
show_table("Forest", forest)
show_table("Grassland", grass)

print("\n--- Comparison (Available Energy) ---")
for (lvl, f_e, _, _), (_, g_e, _, _) in zip(forest, grass):
    print(f"{lvl:<12} Forest: {f_e:>9.2f} | Grassland: {g_e:>9.2f} | Diff: {f_e - g_e:>+9.2f}")

x = np.arange(len(LEVELS))
plt.figure(figsize=(8, 4.5))
plt.bar(x - 0.18, [r[1] for r in forest], 0.36, label="Forest")
plt.bar(x + 0.18, [r[1] for r in grass], 0.36, label="Grassland")
plt.yscale("log")
plt.xticks(x, LEVELS)
plt.ylabel("Energy (kcal/m^2/yr, log scale)")
plt.title("Ecosystem Energy Flow (10% Rule)")
plt.legend()
plt.grid(axis="y", linestyle="--", alpha=0.5)
plt.tight_layout()
plt.savefig("energy_flow.png", dpi=200)
plt.show()
