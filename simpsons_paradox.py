def rate(s, n):
    return s / n if n else 0

def ask_int(prompt, minimum=0):
    while True:
        try:
            value = int(input(prompt))
            if value >= minimum:
                return value
        except ValueError:
            pass
        print(f"Please enter a whole number of at least {minimum}.")

def read_data():
    treatments = [t.strip() for t in input("Treatment names(e.g A, B): ").split(",") if t.strip()]
    groups = [g.strip() for g in input("Group names(e.g small, large): ").split(",") if g.strip()]
    if len(treatments) < 2 or len(groups) < 2:
        raise SystemExit("You need at least 2 treatments and 2 groups.")

    data = {t: {} for t in treatments}
    for t in treatments:
        for g in groups:
            print(f"{t} / {g}")
            n = ask_int("total: ", 1)
            while True:
                s = ask_int("successes: ")
                if s <= n:
                    break
                print("Successes can't be more than the total.")
            data[t][g] = (s, n)
    return data


def analyse(data):
    treatments = list(data)
    groups = list(data[treatments[0]])

    overall = {t: rate(sum(s for s, n in data[t].values()), sum(n for s, n in data[t].values())) for t in treatments}
    overall_winner = max(overall, key=overall.get)

    group_winners = {g: max(treatments, key=lambda t: rate(*data[t][g])) for g in groups}
    winners = set(group_winners.values())
    paradox = len(winners) == 1 and overall_winner not in winners

    total = sum(n for t in treatments for s, n in data[t].values())
    weights = {g: sum(data[t][g][1] for t in treatments) / total for g in groups}
    adjusted = {t: sum(rate(*data[t][g]) * weights[g] for g in groups) for t in treatments}
    adjusted_winner = max(adjusted, key=adjusted.get)

    print("\nRates by group:")
    for g in groups:
        print(f"  {g}: " + ", ".join(f"{t} {rate(*data[t][g]):.1%}" for t in treatments) + f"  -> {group_winners[g]}")
    print("Overall: " + ", ".join(f"{t} {overall[t]:.1%}" for t in treatments) + f"  -> {overall_winner}")
    print("Adjusted: " + ", ".join(f"{t} {adjusted[t]:.1%}" for t in treatments) + f"  -> {adjusted_winner}")

    if paradox:
        print(f"\nSimpson's paradox: Yes. {overall_winner} only looks better overall because of the group mix.")
        print(f"Real winner: {adjusted_winner}")
    elif len(winners) > 1:
        print("\nNo paradox, but the winner depends on the group, so there's no single best option.")
    else:
        print(f"\nNo paradox. {adjusted_winner} wins in every group and overall.")


if __name__ == "__main__":
    analyse(read_data())