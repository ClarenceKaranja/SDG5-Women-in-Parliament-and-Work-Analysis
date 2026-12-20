"""Turn the raw World Bank files into the results tables and the dashboard data.

Run from anywhere:  python src/build.py
"""
import pandas as pd

import worldbank as wb

SEATS, WORK = "SG.GEN.PARL.ZS", "SL.TLF.CACT.FE.ZS"
FIRST, LAST = 2000, 2025


def compare(seats, work, people):
    """Both figures now and in 2000, one row per country."""
    return pd.DataFrame({"country": people["name"], "seats": seats[LAST], "work": work[LAST], "seats_then": seats[FIRST], "work_then": work[FIRST]}).reindex(people.index)


def links(table):
    """Rank correlation between seats and work: levels now, then changes since 2000."""
    now, both = table.dropna(subset=["seats", "work"]), table.dropna()
    return (len(now), now["seats"].corr(now["work"], method="spearman"),
            len(both), (both["seats"] - both["seats_then"]).corr(both["work"] - both["work_then"], method="spearman"))


def main():
    """Build everything."""
    seats, work = wb.load(SEATS), wb.load(WORK)
    people = wb.countries(SEATS)
    table = compare(seats, work, people)
    n, level, m, change = links(table)
    now = table["seats"].dropna()
    head = {
        "last": LAST, "world": round(seats.loc["WLD", LAST]), "world_2000": round(seats.loc["WLD", FIRST]),
        "kenya": round(seats.loc["KEN", LAST]), "kenya_2000": round(seats.loc["KEN", FIRST]), "rwanda": round(seats.loc["RWA", LAST]),
        "countries": n, "link": round(float(level), 2), "change_countries": m, "change_link": round(float(change), 2),
        "seats_countries": len(now), "half": int((now >= 50).sum()), "under10": int((now < 10).sum()),
    }
    wb.write_table("seats_and_work", table.round(1).rename_axis("code").reset_index())
    wb.publish(5, head, {"seats": seats, "work": work}, people)
    return table


if __name__ == "__main__":
    main()
