import matplotlib.pyplot as plt

SOURCES = [
    ("Coal", "Non-Renewable"),
    ("Petroleum", "Non-Renewable"),
    ("Solar", "Renewable"),
    ("Wind", "Renewable"),
    ("Biomass", "Renewable"),
]

energy = {}
for name, _ in SOURCES:
    while (val := float(input(f"{name} (kWh): "))) < 0:
        print("Enter a non-negative number.")
    energy[name] = val

total = sum(energy.values())
if total == 0:
    print("Total energy is 0 kWh.")
    raise SystemExit

print(f"\n{'Source':<12} {'Category':<15} {'kWh':>10} {'Share':>8}")
for name, cat in SOURCES:
    pct = energy[name] / total * 100
    print(f"{name:<12} {cat:<15} {energy[name]:>10.2f} {pct:>7.2f}%")

ren = sum(energy[n] for n, c in SOURCES if c == "Renewable")
non_ren = total - ren
top = max(energy, key=energy.get)

print(f"\nRenewable: {ren:.2f} kWh ({ren/total*100:.2f}%)")
print(f"Non-Renewable: {non_ren:.2f} kWh ({non_ren/total*100:.2f}%)")
print(f"Max Contributor: {top} ({energy[top]:.2f} kWh)")

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10, 4))
ax1.bar(energy.keys(), energy.values(), color=["#4b5563", "#78716c", "#f59e0b", "#0ea5e9", "#16a34a"])
ax1.set(title="By Source", ylabel="kWh")
ax2.pie([ren, non_ren], labels=["Renewable", "Non-Renewable"], autopct="%1.1f%%", colors=["#16a34a", "#64748b"])
ax2.set_title("Renewable vs Non-Renewable")
plt.tight_layout()
plt.savefig("energy_comparison.png", dpi=150)
plt.show()
