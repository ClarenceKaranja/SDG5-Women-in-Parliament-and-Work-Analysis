"""Check the published figures against the raw files, without using build.py.

Run:  python src/check.py
"""
import sys

from checklib import claims, expect, finish, headline, opening, points_match, read


def ranks(values):
    """Average ranks, so ties share a rank."""
    order = sorted(values)
    return [order.index(v) + (order.count(v) + 1) / 2 for v in values]


def link(pairs):
    """Spearman rank correlation of [(x, y), ...]."""
    a, b = (ranks([p[i] for p in pairs]) for i in (0, 1))
    ma, mb = sum(a) / len(a), sum(b) / len(b)
    top = sum((x - ma) * (y - mb) for x, y in zip(a, b))
    return top / (sum((x - ma) ** 2 for x in a) * sum((y - mb) ** 2 for y in b)) ** 0.5


def main():
    """Run every check."""
    head, data = opening()
    seats, work = read("SG.GEN.PARL.ZS"), read("SL.TLF.CACT.FE.ZS")
    points_match(data, {"seats": (seats, 1), "work": (work, 1)})

    def has(code, *years):
        return all(y in t.get(code, {}) for t in (seats, work) for y in years)

    now = [c for c in data["countries"] if has(c, 2025)]
    both = [c for c in now if has(c, 2000)]
    level = link([(seats[c][2025], work[c][2025]) for c in now])
    change = link([(seats[c][2025] - seats[c][2000], work[c][2025] - work[c][2000]) for c in both])
    held = {c: seats[c][2025] for c in data["countries"] if 2025 in seats.get(c, {})}
    expect(abs(level) < 0.2 and abs(change) < 0.3, "both links are weak, as the page says")
    expect(max(held, key=held.get) == "RWA", "Rwanda has the highest share")
    headline(head, {
        "last": max(seats["WLD"]), "world": seats["WLD"][2025], "world_2000": seats["WLD"][2000], "kenya": seats["KEN"][2025], "kenya_2000": seats["KEN"][2000], "rwanda": seats["RWA"][2025],
        "countries": len(now), "link": level, "change_countries": len(both), "change_link": change,
        "seats_countries": len(held), "half": sum(v >= 50 for v in held.values()), "under10": sum(v < 10 for v in held.values()),
    }, dict.fromkeys(("world", "world_2000", "kenya", "kenya_2000", "rwanda"), 0.5001) | {"link": 0.0051, "change_link": 0.0051})
    claims(f"Women hold {head['world']} of every 100 seats in the world's parliaments, up from {head['world_2000']} in 2000")
    return finish()


if __name__ == "__main__":
    sys.exit(main())
