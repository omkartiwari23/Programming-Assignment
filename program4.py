import matplotlib.pyplot as plt

aqi = float(input("AQI: "))
ph = float(input("Water pH: "))
turb = float(input("Turbidity (NTU): "))
do = float(input("Dissolved Oxygen (mg/L): "))
noise = float(input("Noise (dB): "))
limit = float(input("Noise limit (dB): "))

aqi_cat = (
    "Good" if aqi <= 50 else "Satisfactory" if aqi <= 100 else
    "Moderate" if aqi <= 200 else "Poor" if aqi <= 300 else
    "Very Poor" if aqi <= 400 else "Severe"
)
ph_ok = 6.5 <= ph <= 8.5
noise_ok = noise <= limit

scores = {
    "Air": min(aqi / 500 * 100, 150),
    "Water": max(0 if ph_ok else 100, (turb / 5) * 50, max(0, (5 - do) / 5 * 100)),
    "Noise": max(0, (noise - limit) / max(limit, 1) * 100 + 50) if not noise_ok else 30,
}
worst = max(scores, key=scores.get)

print(f"\nAQI: {aqi} ({aqi_cat}) | pH: {'OK' if ph_ok else 'OUT OF RANGE'} | Noise: {'OK' if noise_ok else 'EXCEEDED'}")
print(f"Most polluted: {worst}")
if aqi > 100:
    print("- Air: Use public transit, dust suppression, and stack filters.")
if not ph_ok or turb > 5 or do < 5:
    print("- Water: Neutralize pH, filter turbidity, and aerate effluents.")
if not noise_ok:
    print("- Noise: Add acoustic barriers, silencers, and curfew controls.")

plt.bar(list(scores.keys()), list(scores.values()), color=["#2b6cb0", "#2f855a", "#c53030"])
plt.ylabel("Severity Score")
plt.title("Pollution Comparison")
plt.tight_layout()
plt.savefig("pollution_report.png", dpi=150)
print("Saved: pollution_report.png")


