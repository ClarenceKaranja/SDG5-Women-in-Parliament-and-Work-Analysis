/* SDG 5 dashboard. Every figure shown comes from data.js, which src/build.py writes. */
(function () {
  "use strict";
  const { lineChart, scatter, bars, countryList, placeList, at, guess, SHAPES, dates } = window.SDGKit;
  const D = window.SDG_DATA, H = D.head;
  const $ = (id) => document.getElementById(id);
  const pct = (v) => `${v.toFixed(1)}%`;
  const SEATS = "var(--c1)", WORK = "var(--c2)";

  guess({ shape: SHAPES.seat[0], size: SHAPES.seat[1], columns: 20, truth: H.kenya, near: 3,
    reveal: [`It is ${H.kenya} of every 100.`, `That is up from ${H.kenya_2000} in 2000. In Rwanda, the highest in the world, it is ${H.rwanda}.`] });

  const place = $("place");
  placeList(place, D, (id, c) => (c.s.seats || []).length && (c.s.work || []).length);
  let chart;
  function draw() {
    const p = D.regions[place.value] || D.countries[place.value], s = p.s.seats[p.s.seats.length - 1], w = p.s.work[p.s.work.length - 1];
    $("says").textContent = `${p.name}: women held ${pct(s[1])} of seats in ${s[0]}, and ${pct(w[1])} of women were in work or looking for it in ${w[0]}.`;
    const view = { series: [{ name: "Seats held by women", colour: SEATS, values: p.s.seats }, { name: "Women in work", colour: WORK, values: p.s.work }], format: pct, tick: (t) => `${t}%`,
      from: 1997, to: H.last, max: 100, height: 320, label: `${p.name}: share of parliamentary seats held by women and share of women in work since 1997.` };
    if (chart) chart.update(view); else chart = lineChart($("lines"), view);
  }
  place.value = "KEN"; place.addEventListener("change", draw); draw();

  const dots = Object.entries(D.countries).map(([id, c]) => ({ id, name: c.name, x: at(c.s.seats, H.last), y: at(c.s.work, H.last), colour: c.region === "SSF" ? "var(--c2)" : "var(--c1)" })).filter((p) => p.x !== null && p.y !== null);
  const country = $("country"), names = Object.fromEntries(Object.entries(D.regions).map(([k, r]) => [k, r.name]));
  countryList(country, D.countries, names, (id) => dots.some((p) => p.id === id));
  const plot = scatter($("scatter"), { points: dots, chosen: "KEN", x: [0, 70], y: [0, 100], xTicks: [0, 10, 20, 30, 40, 50, 60], xTicksSmall: [0, 20, 40, 60], yTicks: [0, 25, 50, 75, 100], xTick: (t) => `${t}%`, yTick: (t) => `${t}%`,
    xName: "Seats held by women (up: women in work)", key: [["Sub-Saharan Africa", "var(--c2)"], ["Other countries", "var(--c1)"]],
    describe: (p) => `women hold ${pct(p.x)} of seats, and ${pct(p.y)} of women are in work or looking for it.`,
    columns: [["Country", (p) => p.name], ["Seats held by women", (p) => pct(p.x)], ["Women in work", (p) => pct(p.y)]],
    label: `Women in parliament and women in work by country in ${H.last}.`, onPick: (id) => { country.value = id; plot.update({ chosen: id }); } });
  country.value = "KEN"; country.addEventListener("change", () => plot.update({ chosen: country.value }));

  const ranked = Object.values(D.countries).map((c) => ({ name: c.name, v: at(c.s.seats, H.last) })).filter((r) => r.v !== null).sort((a, b) => b.v - a.v);
  const list = (rows) => ({ max: 100, rows: rows.map((r) => ({ name: r.name, values: [{ value: r.v, text: r.v.toFixed(1), colour: SEATS }] })) });
  bars($("most"), list(ranked.slice(0, 10))); bars($("fewest"), list(ranked.slice(-10).reverse()));

  $("dates").textContent = dates(D.sources);
})();
