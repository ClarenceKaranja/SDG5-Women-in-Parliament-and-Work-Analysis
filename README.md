# SDG 5: Do more women in parliament mean more women in work?

An interactive dashboard on women in national parliaments and women in the labour force. Part of a series with one project for each Sustainable Development Goal.

**Finding.** There is little sign of it. Women hold 27 of every 100 seats in the world's parliaments, up from 14 in 2000, but countries with more women in parliament do not tend to have more women in work.

![Two charts. Left: the share of seats held by women in Rwanda, Kenya and the world since 2000. Right: women in parliament against women in work, a cloud of points with no clear pattern.](results/parliament_and_work.png)

## Open the dashboard

Download the project and open `dashboard/index.html` in a browser. It needs no server and no internet connection. You can:

- guess how many seats women hold in Kenya, then check
- follow parliament and work in any country
- see every country on one chart
- see where women hold the most and fewest seats

## Problem

SDG 5 tracks women's place in politics and in the economy. It is easy to assume that progress in one brings progress in the other. This project tests that.

## Key findings

- Women held 27 of every 100 parliamentary seats worldwide in 2025, up from 14 in 2000.
- Across 166 countries, the rank correlation between women's seats and women's labour force participation is 0.15. For changes since 2000 in 137 countries it is 0.17.
- Rwanda had the highest share of seats, 64 of every 100. Kenya had 23, up from 4 in 2000.
- Women held at least half the seats in 7 of 184 countries and fewer than one in ten in 21.

## Data and ethics

| Series | Code | Original source |
|---|---|---|
| Seats held by women in national parliaments, % | `SG.GEN.PARL.ZS` | Inter-Parliamentary Union |
| Women aged 15 and over in the labour force, % | `SL.TLF.CACT.FE.ZS` | International Labour Organization, modelled |

Licence: CC BY 4.0, as stated in the World Bank's record for each series. Download date, web address and checksum for each file are in [`data/sources.json`](data/sources.json).

The data are national and regional figures, with no personal information. Limits to keep in mind:

- No link between countries does not prove that women in parliament change nothing. It shows only that this measure of work does not follow.
- Many women work because they must. In poorer countries, high rates often mean farm work or selling goods for little pay.
- Some countries reserve seats for women by law and others do not.
- Holding a seat is not the same as holding power.
- Labour force figures are modelled, so they are smoother than real life. They leave out unpaid care and housework.
- There is no forecast here. Seats change at elections, in steps that a trend cannot see.

## Methods

1. **Link between countries.** Spearman rank correlation for 2025, across countries with both figures.
2. **Link in changes.** The same for changes between 2000 and 2025, across countries with all four figures.
3. **No forecast.** Seats change at elections, in steps that a trend cannot see.

## Reproduce it

Python 3.13.

```
pip install -r requirements.txt
python src/build.py
python src/check.py
```

`build.py` rebuilds every table and the dashboard data from the files in `data/raw`. `check.py` recalculates the published figures with separate code and confirms they match. To refresh the data, run `python src/download_data.py` first; newer files will change the results. [`notebooks/main.ipynb`](notebooks/main.ipynb) walks through the analysis.

## Future improvements

- Add local government seats and women in management.
- Mark which countries reserve seats for women, and when they began.

Author: Clarence Karanja
