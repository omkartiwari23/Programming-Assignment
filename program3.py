def main():
    n = int(input("Enter number of species to record: "))
    if n <= 0:
        return print("No species recorded.")

    cats = {"1": "Common", "2": "Endangered", "3": "Endemic"}
    records = []

    for i in range(1, n + 1):
        print(f"\n--- Species {i}/{n} ---")
        name = input("Species Name: ").strip()
        sp_type = input("Type (Plant/Animal): ").strip().capitalize()
        pop = max(0, int(input("Population Count: ")))
        cat = cats.get(input("Category [1=Common, 2=Endangered, 3=Endemic]: ").strip(), "Common")
        records.append({"name": name, "type": sp_type, "pop": pop, "cat": cat})

    total_pop = sum(r["pop"] for r in records)
    low_pop = min(r["pop"] for r in records)
    lowest = [r for r in records if r["pop"] == low_pop]
    endangered = [r for r in records if r["cat"] == "Endangered"]
    endemic = [r for r in records if r["cat"] == "Endemic"]

    print(f"\n{'No.':<4} {'Species Name':<24} {'Type':<10} {'Pop':>8} {'Category':<12}")
    print("-" * 62)
    for i, r in enumerate(records, 1):
        print(f"{i:<4} {r['name']:<24} {r['type']:<10} {r['pop']:>8} {r['cat']:<12}")

    print("\n=== Population Analysis ===")
    print(f"Total Species      : {n}")
    print(f"Total Population   : {total_pop}")
    print(f"Lowest Population  : {', '.join(f'{r['name']} ({r['pop']})' for r in lowest)}")
    print(f"Endangered Species : {len(endangered)}/{n} ({len(endangered)/n*100:.2f}%)")

    print("\n=== Conservation Recommendations ===")
    if endangered:
        print(f"- Protect Endangered ({', '.join(r['name'] for r in endangered)}): Sanctuaries & captive breeding.")
    if endemic:
        print(f"- Preserve Endemic ({', '.join(r['name'] for r in endemic)}): Protect native habitats & corridors.")
    if any(r["pop"] < 50 for r in records):
        print("- Low Population (<50): Conduct regular census surveys & control invasive species.")
    if not endangered and not endemic and all(r["pop"] >= 50 for r in records):
        print("- All species are stable. Continue periodic monitoring.")

if __name__ == "__main__":
    main()
