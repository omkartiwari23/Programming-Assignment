area = float(input("Rooftop area (m^2): "))
rainfall = float(input("Annual rainfall (mm): "))
efficiency = float(input("Collection efficiency (0-1): "))
people = int(input("Number of people: "))
daily_use = float(input("Daily water use (L/person/day): "))

harvested_m3 = (area * rainfall * efficiency) / 1000
demand_m3 = (people * daily_use * 365) / 1000
coverage = (harvested_m3 / demand_m3) * 100 if demand_m3 > 0 else 0

print(f"\nRainwater Harvested: {harvested_m3:.2f} m^3/year")
print(f"Annual Water Demand: {demand_m3:.2f} m^3/year")
print(f"Demand Fulfilled:    {coverage:.2f}%")

print("\nConservation Measures:")
print("- Add a leaf filter and first-flush diverter.")
print("- Fix leaks and use low-flow taps.")
if coverage < 50:
    print("- Add groundwater recharge pits and greywater reuse.")
else:
    print("- Store excess water in tanks and use drip irrigation.")
