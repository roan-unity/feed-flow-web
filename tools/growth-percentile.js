/* Feed Flow growth percentile calculator: WHO Child Growth Standards, LMS method, birth to 24 months.
 * The WHO's L, M and S values come from the JSON in the page (built from scripts/tools/who-growth.json).
 * Corrected age follows the Feed Flow app (CorrectedAge.swift). Nothing entered is stored or sent:
 * no cookie, no storage, no request, nothing in the address bar. */
(function (root) {
  "use strict";
  var LAST = 730, MONTH = 30.4375, TERM = 280, EARLY = 21, PRETERM = 22, ZS = [-1.880794, -1.036433, 0, 1.036433, 1.880794];

  function lms(t, nodes, day) {
    var lo = 0, hi = nodes.length - 1;
    while (hi - lo > 1) { var mid = (lo + hi) >> 1; if (nodes[mid] <= day) lo = mid; else hi = mid; }
    var f = Math.max(0, Math.min(1, (day - nodes[lo]) / (nodes[hi] - nodes[lo])));
    function at(v) { return typeof v === "number" ? v : v[lo] + (v[hi] - v[lo]) * f; }
    return [at(t.L), at(t.M), at(t.S)];
  }
  function zOf(v, p) { return Math.abs(p[0]) < 1e-9 ? Math.log(v / p[1]) / p[2] : (Math.pow(v / p[1], p[0]) - 1) / (p[0] * p[2]); }
  function valAt(z, p) { return Math.abs(p[0]) < 1e-9 ? p[1] * Math.exp(p[2] * z) : p[1] * Math.pow(1 + p[0] * p[2] * z, 1 / p[0]); }
  function cdf(z) { // Normal distribution from the Numerical Recipes erfc approximation (relative error below 1.2e-7)
    var x = Math.abs(z) / Math.SQRT2, t = 1 / (1 + 0.5 * x);
    var r = t * Math.exp(-x * x - 1.26551223 + t * (1.00002368 + t * (0.37409196 + t * (0.09678418 + t * (-0.18628806 + t * (0.27886807 + t * (-1.13520398 + t * (1.48851587 + t * (-0.82215223 + t * 0.17087277)))))))));
    return z >= 0 ? 1 - r / 2 : r / 2;
  }
  // The number a parent reads, as WHOGrowthData.percentile in the app: never rounded toward the 3rd to 97th band.
  function printed(pct) {
    var r = Math.round(pct);
    if (pct < 3 - 1e-6) r = Math.min(r, 2);
    if (pct > 97 + 1e-6) r = Math.max(r, 98);
    return Math.min(99, Math.max(1, r));
  }
  // The age the WHO curve reads, as CorrectedAge.growthCurveWeeks: {day} or {day: null} before term.
  function curveAge(chrono, gaDays) {
    var early = gaDays == null ? 0 : Math.max(0, TERM - gaDays);
    if (early >= PRETERM && chrono <= LAST) {
      var c = chrono - early;
      if (c >= 0) return { day: c, corrected: true, early: early };
      return { day: -c <= EARLY ? 0 : null, corrected: true, early: early, toTerm: -c };
    }
    return { day: chrono, corrected: false, early: early };
  }
  // 24 months typed as months is 730.5 days, and a second birthday is 731 days away across a leap day: both are day 730.
  function upToTwo(chrono, twoOrUnder) { return twoOrUnder && chrono > LAST ? LAST : chrono; }
  function measure(table, nodes, day, value) {
    var p = lms(table, nodes, day), z = zOf(value, p), pct = cdf(z) * 100;
    return { z: z, pct: pct, shown: printed(pct) };
  }
  var api = { lms: lms, zOf: zOf, valAt: valAt, cdf: cdf, printed: printed, curveAge: curveAge, upToTwo: upToTwo, measure: measure, ZS: ZS };
  root.FFGrowth = api;

  var doc = root.document, el = doc && doc.getElementById("gpData");
  if (!el) return;
  var data = JSON.parse(el.textContent), u = data.ui, N = data.d, U = u.units;
  var form = doc.getElementById("gpForm"), out = doc.getElementById("gpResult"), chart = doc.getElementById("gpChart"), tabs = doc.getElementById("gpTabs");
  var langs = navigator.languages && navigator.languages.length ? navigator.languages : [navigator.language || ""];
  var loc = langs.filter(function (l) { return l.slice(0, 2) === u.lang; })[0] || u.locale;
  var units = u.defaultUnits || "metric", mode = "dates", active = "weight", allowed = {}, hadDot = false, SVGNS = "http://www.w3.org/2000/svg";
  langs.some(function (l) { var r = (l.split("-")[1] || "").toUpperCase(); if (r) { units = u.imperial.indexOf(r) >= 0 ? "us" : "metric"; return true; } });
  var KG_LB = 0.45359237, IN = 2.54;

  function $(id) { return doc.getElementById(id); }
  function esc(s) { return String(s).replace(/[&<>"]/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]; }); }
  // {n} is a value; {n|day|days} is the word for that value, singular or plural (French: under 2 is singular).
  function fill(s, o) {
    return s.replace(/\{(\w+)(?:\|([^|}]*)\|([^}]*))?\}/g, function (m, k, one, many) {
      if (o[k] == null) return m;
      if (one == null) return o[k];
      var n = Math.abs(+o[k]);
      return (u.lang === "fr" ? n < 2 : n === 1) ? one : many;
    });
  }
  function num(id) { var v = $(id).value.trim().replace(",", "."); return v === "" || isNaN(+v) ? null : +v; }
  function badNum(id) { var v = $(id).value.trim(), n = num(id); return v !== "" && (n == null || n < 0); } // letters, or below zero
  function fmt(v, d) { return v.toLocaleString(loc, { minimumFractionDigits: d, maximumFractionDigits: d }); }
  function ord(n) {
    if (u.ord === "fr") return n === 1 ? "1er" : n + "e";
    if (u.ord !== "en") return String(n);
    var s = n % 100 >= 11 && n % 100 <= 13 ? "th" : ["th", "st", "nd", "rd"][n % 10] || "th";
    return n + s;
  }
  function dayNum(s) { var m = /^(\d{4})-(\d{2})-(\d{2})$/.exec(s || ""); return m ? Date.UTC(+m[1], +m[2] - 1, +m[3]) / 864e5 : null; }
  function today() { var d = new Date(); return d.getFullYear() + "-" + String(d.getMonth() + 1).padStart(2, "0") + "-" + String(d.getDate()).padStart(2, "0"); }
  function ageText(days, long) {
    var a = long ? u.ageLong : u.age, d = Math.round(days);
    if (d === 0 && u.birth) return long ? u.birth[1] : u.birth[0];
    if (!long && d >= 91) return fill(u.age.m, { m: fmt(Math.round(days / MONTH * 10) / 10, days / MONTH >= 10 ? 0 : 1) });
    if (d < 14 && long) return fill(a.d, { d: d });
    var w = Math.floor(d / 7), r = d % 7;
    if (!long && d < 7) return fill(u.age.d, { n: d });
    return r ? fill(a.wd, { w: w, d: r }) : fill(a.w, { w: w });
  }
  function shown(metric, kg) { // a value in the chosen units, as text
    if (metric === "weight") {
      if (units === "metric") return fmt(kg, kg < 10 ? 2 : 1) + " " + U.kg;
      var oz = kg / KG_LB * 16, lb = Math.floor(oz / 16 + 1e-9);
      return lb + " " + U.lb + " " + fmt(oz - lb * 16, 1).replace(/[.,]0$/, "") + " " + U.oz;
    }
    return units === "metric" ? fmt(kg, 1) + " " + U.cm : fmt(kg / IN, 1) + " " + U["in"];
  }
  function toDisplay(metric, v) { return metric === "weight" ? (units === "metric" ? v : v / KG_LB) : (units === "metric" ? v : v / IN); }

  var held = null; // what was typed before a units switch: the exact values and the parent's own digits
  function readValue(metric) {
    if (held) return held.v[metric];
    if (metric === "weight") {
      var a = num("gp-weight"), oz = units === "us" ? num("gpWoz") : null;
      if (a == null && oz == null) return null;
      var kg = units === "metric" ? a : ((a || 0) + (oz || 0) / 16) * KG_LB;
      return kg > 0 ? kg : null;
    }
    var v = num("gp-" + metric);
    return v != null && v > 0 ? (units === "metric" ? v : v * IN) : null;
  }
  function readAge() {
    if (mode === "dates") {
      var b = dayNum($("gpBorn").value), m = dayNum($("gpMeasured").value);
      if (b == null || m == null) return null;
      if (m > dayNum(today())) return { bad: true, future: true };
      if (m < b) return { bad: true };
      var bd = new Date(b * 864e5), two = Date.UTC(bd.getUTCFullYear() + 2, bd.getUTCMonth(), bd.getUTCDate()) / 864e5;
      return { chrono: upToTwo(m - b, m <= two) };
    }
    var n = num("gpAgeN"), unit = form.querySelector('input[name="ageUnit"]:checked');
    if (n == null || n < 0) return null;
    var weeks = unit && unit.value === "weeks";
    return { chrono: upToTwo(n * (weeks ? 7 : MONTH), !weeks && n <= 24) };
  }

  function draw(metric, sex, dot) {
    var key = metric + "-" + sex, t = data.t[key], W = Math.max(280, chart.clientWidth || 320), H = W < 560 ? 300 : 360;
    var pl = 42, pr = 48, pt = 28, pb = 32, iw = W - pl - pr, ih = H - pt - pb;
    // Under 6 months (corrected) the chart shows birth to 6 months, so the dot is not crowded against the left axis.
    var maxDay = dot && dot.day < 6 * MONTH ? Math.round(6 * MONTH) : LAST, maxM = maxDay === LAST ? 24 : 6;
    var DAYS = N.filter(function (d) { return d < maxDay; }).concat([maxDay]);
    var curves = ZS.map(function (z) { return DAYS.map(function (d) { return toDisplay(metric, valAt(z, lms(t, N, d))); }); });
    var lo = curves[0][0], hi = curves[4][DAYS.length - 1];
    if (dot) { lo = Math.min(lo, dot.y); hi = Math.max(hi, dot.y); }
    var span = hi - lo, steps = [0.5, 1, 2, 2.5, 5, 10, 20], step = steps.filter(function (s) { return span / s <= 7; })[0] || 20;
    lo = Math.floor((lo - span * 0.03) / step) * step; hi = Math.ceil((hi + span * 0.03) / step) * step;
    function X(d) { return pl + d / maxDay * iw; }
    function Y(v) { return pt + (hi - v) / (hi - lo) * ih; }
    var s = [];
    for (var v = lo; v <= hi + 1e-9; v += step) s.push('<line class="gp-gl" x1="' + pl + '" x2="' + (pl + iw) + '" y1="' + Y(v).toFixed(1) + '" y2="' + Y(v).toFixed(1) + '"/><text class="gp-tick" x="' + (pl - 7) + '" y="' + (Y(v) + 4).toFixed(1) + '" text-anchor="end">' + fmt(v, step % 1 ? 1 : 0) + "</text>");
    var unitLabel = metric === "weight" ? (units === "metric" ? U.kg : U.lb) : (units === "metric" ? U.cm : U["in"]);
    s.push('<text class="gp-tick gp-unit-lab" x="' + (pl - 7) + '" y="' + (pt - 14) + '" text-anchor="end">' + unitLabel + "</text>");
    var tickEnd = -1e9, tickStep = maxM === 24 ? 3 : 1, every = maxM === 24 ? (W < 480 ? 6 : 3) : (W < 480 ? 2 : 1);
    for (var m = 0; m <= maxM; m += tickStep) {
      var x = X(Math.min(maxDay, m * MONTH));
      s.push('<line class="gp-xt" x1="' + x.toFixed(1) + '" x2="' + x.toFixed(1) + '" y1="' + (pt + ih) + '" y2="' + (pt + ih + 5) + '"/>');
      if (m % every !== 0) continue;
      // A label that would run into the one before it is left out. The unit is written once, after the last number.
      var lab = String(m), lw0 = lab.length * 8, x0 = x - lw0 / 2;
      if (x0 < tickEnd + 8 || x0 + lw0 > pl + iw + 10) continue;
      tickEnd = x0 + lw0;
      s.push('<text class="gp-tick" x="' + x.toFixed(1) + '" y="' + (pt + ih + 20) + '" text-anchor="middle">' + lab + "</text>");
    }
    s.push('<text class="gp-tick gp-unit-lab" x="' + (pl + iw + 12) + '" y="' + (pt + ih + 20) + '">' + u.axisUnit + "</text>");
    var band = curves[4].map(function (v, i) { return X(DAYS[i]).toFixed(1) + "," + Y(v).toFixed(1); }).concat(curves[0].map(function (v, i) { return X(DAYS[i]).toFixed(1) + "," + Y(v).toFixed(1); }).reverse());
    s.push('<polygon class="gp-band" points="' + band.join(" ") + '"/>');
    var ends = [];
    curves.forEach(function (c, i) {
      s.push('<polyline class="gp-pl' + (i === 2 ? " is-mid" : "") + '" points="' + c.map(function (v, j) { return X(DAYS[j]).toFixed(1) + "," + Y(v).toFixed(1); }).join(" ") + '"/>');
      ends.push({ y: Y(c[c.length - 1]), label: u.lines[i] });
    });
    var gap = 15; // keep end labels apart: push down from the top, then back up from the bottom
    var order = ends.slice().sort(function (a, b) { return a.y - b.y; });
    order.forEach(function (e, i) { e.ly = Math.max(e.y, i ? order[i - 1].ly + gap : pt + 4); });
    for (var k = order.length - 1; k >= 0; k--) order[k].ly = Math.min(order[k].ly, k === order.length - 1 ? pt + ih : order[k + 1].ly - gap);
    ends.forEach(function (e) { s.push('<text class="gp-end" x="' + (pl + iw + 6) + '" y="' + (e.ly + 4).toFixed(1) + '">' + e.label + "</text>"); });
    if (dot) {
      // The label sits in clear space beside the dot, joined by a short leader, and never crosses a curve or the plot edge.
      var dx = X(dot.day), dy = Y(dot.y), parts = dot.label.split(" \u00b7 "), lw = 0;
      parts.forEach(function (p) { lw = Math.max(lw, p.length); });
      var tw = lw * 7.6 + 18, th = parts.length * 17 + 12, hit = [];
      curves.forEach(function (c) { for (var j = 0; j < c.length - 1; j++) {
        var x1 = X(DAYS[j]), y1 = Y(c[j]), x2 = X(DAYS[j + 1]), y2 = Y(c[j + 1]), n = Math.max(1, Math.ceil(Math.max(Math.abs(x2 - x1), Math.abs(y2 - y1)) / 2));
        for (var q = 0; q <= n; q++) hit.push([x1 + (x2 - x1) * q / n, y1 + (y2 - y1) * q / n]);
      } });
      function clear(bx, by) { return !hit.some(function (h) { return h[0] > bx - 4 && h[0] < bx + tw + 4 && h[1] > by - 4 && h[1] < by + th + 4; }); }
      function cross(ax, ay, bx, by) { // how many curve segments the leader line from the dot to the label crosses
        var n = 0;
        curves.forEach(function (c) { for (var j = 0; j < c.length - 1; j++) {
          var x1 = X(DAYS[j]), y1 = Y(c[j]), x2 = X(DAYS[j + 1]), y2 = Y(c[j + 1]);
          var d = (bx - ax) * (y2 - y1) - (by - ay) * (x2 - x1);
          if (Math.abs(d) < 1e-9) continue;
          var tt = ((x1 - ax) * (y2 - y1) - (y1 - ay) * (x2 - x1)) / d, uu = ((x1 - ax) * (by - ay) - (y1 - ay) * (bx - ax)) / d;
          if (tt > 0 && tt < 1 && uu >= 0 && uu <= 1) n++;
        } });
        return n;
      }
      var best = null, bestCross = 1e9;
      for (var rad = 26; rad <= 190 && bestCross > 0; rad += 8) for (var ang = 0; ang < 360 && bestCross > 0; ang += 15) {
        var cx = dx + Math.cos(ang * Math.PI / 180) * (rad + tw / 2 * Math.abs(Math.cos(ang * Math.PI / 180))), cy = dy - Math.sin(ang * Math.PI / 180) * (rad + th / 2 * Math.abs(Math.sin(ang * Math.PI / 180)));
        var bx0 = cx - tw / 2, by0 = cy - th / 2;
        if (bx0 < pl + 2 || bx0 + tw > pl + iw - 2 || by0 < pt - 18 || by0 + th > pt + ih - 2) continue;
        if (!clear(bx0, by0)) continue;
        var kc = cross(dx, dy, Math.max(bx0, Math.min(bx0 + tw, dx)), Math.max(by0, Math.min(by0 + th, dy)));
        if (kc < bestCross) { bestCross = kc; best = { x: bx0, y: by0 }; }
      }
      if (!best) best = { x: Math.max(pl + 2, Math.min(pl + iw - tw - 2, dx - tw / 2)), y: dy - 14 > pt + th + 4 ? dy - th - 14 : dy + 14 };
      var nx = Math.max(best.x, Math.min(best.x + tw, dx)), ny = Math.max(best.y, Math.min(best.y + th, dy));
      s.push('<line class="gp-stem" x1="' + dx.toFixed(1) + '" x2="' + nx.toFixed(1) + '" y1="' + dy.toFixed(1) + '" y2="' + ny.toFixed(1) + '"/>');
      s.push('<g class="gp-call"><rect x="' + best.x.toFixed(1) + '" y="' + best.y.toFixed(1) + '" width="' + tw.toFixed(1) + '" height="' + th + '" rx="8"/>' + parts.map(function (p, i) { return '<text x="' + (best.x + tw / 2).toFixed(1) + '" y="' + (best.y + 19 + i * 17).toFixed(1) + '" text-anchor="middle">' + esc(p) + "</text>"; }).join("") + "</g>");
      s.push('<circle class="gp-dot" cx="' + dx.toFixed(1) + '" cy="' + dy.toFixed(1) + '" r="6.5"/>');
    }
    var label = u.aria + (dot ? ". " + dot.aria : "");
    var fresh = !!dot && !hadDot; hadDot = !!dot; // fade the dot in when it first appears, not on every keystroke or resize
    chart.innerHTML = '<svg' + (fresh ? ' class="is-new"' : "") + ' xmlns="' + SVGNS + '" viewBox="0 0 ' + W + " " + H + '" width="' + W + '" height="' + H + '" role="img" aria-label="' + esc(label) + '">' + s.join("") + "</svg>";
    $("gpTableName").textContent = u.tables[key];
    $("gpTableLink").href = u.tableLinks[key];
  }

  function render() {
    var sexEl = form.querySelector('input[name="sex"]:checked'), sex = sexEl ? sexEl.value : null;
    $("gpDates").hidden = mode !== "dates"; $("gpAge").hidden = mode !== "age";
    $("gpGa").hidden = !$("gpEarly").checked;
    form.querySelectorAll(".gp-oz").forEach(function (e) { e.hidden = units !== "us"; });
    form.querySelectorAll("[data-unit]").forEach(function (e) { e.textContent = e.getAttribute("data-unit") === "weight" ? (units === "us" ? U.lb : U.kg) : (units === "us" ? U["in"] : U.cm); });
    var ga = $("gpEarly").checked ? +$("gpGaW").value * 7 + +$("gpGaD").value : null;
    var age = readAge(), values = {}, entered = [];
    ["weight", "length", "head"].forEach(function (m) { var v = readValue(m); if (v != null) { values[m] = v; entered.push(m); } });
    if (entered.indexOf(active) < 0) active = entered[0] || "weight";
    tabs.hidden = entered.length < 2;
    // Rebuild the tab buttons only when the set changes: a rebuild between mousedown and click (a field's change event
    // on blur) would swallow the tap.
    if (tabs.getAttribute("data-set") !== entered.join()) {
      tabs.setAttribute("data-set", entered.join());
      tabs.innerHTML = entered.map(function (m) { return '<button type="button" role="tab" data-tab="' + m + '">' + u.tab[m] + "</button>"; }).join("");
    }
    tabs.querySelectorAll("[data-tab]").forEach(function (b) { b.setAttribute("aria-selected", String(b.getAttribute("data-tab") === active)); });
    $("gpChartTitle").textContent = sex ? fill(u.chartTitle, { t: u.tableName[active], sex: u.sexWord[sex] }) : fill(u.chartTitleEmpty, { t: u.tableName[active] });
    var html = [], dot = null, cAge = null;
    if (!sex || !age || !entered.length) {
      html.push('<p class="mt-empty">' + (!sex && !age && !entered.length ? u.need : !sex ? u.needSex : !age ? u.needAge : u.needValue) + "</p>");
    } else if (age.bad) {
      html.push('<p class="mt-empty">' + (age.future && u.futureDate ? u.futureDate : u.badDates) + "</p>");
    } else {
      cAge = curveAge(age.chrono, ga);
      var earlyText = cAge.early ? ageText(cAge.early, true) : "";
      if (cAge.day != null && cAge.day > LAST) {
        html.push('<p class="gp-note">' + u.past + ' <a href="' + "https://cdn.who.int/media/docs/default-source/child-growth/child-growth-standards/indicators/instructions-en.pdf" + '" target="_blank" rel="noopener">' + u.pastLink + "</a></p>");
      } else if (cAge.day == null) {
        html.push('<p class="gp-note">' + fill(u.beforeTerm, { e: earlyText, t: ageText(cAge.toTerm, true) }) + "</p>");
      } else {
        entered.forEach(function (m) {
          var r = measure(data.t[m + "-" + sex], N, cAge.day, values[m]), id = m + ":" + values[m].toFixed(4);
          if (Math.abs(r.z) > 5 && !allowed[id]) {
            html.push('<div class="gp-check"><p><strong>' + u.check + "</strong> " + fill(u.checkWhy, { v: esc(shown(m, values[m])) }) + '</p><button type="button" class="gp-anyway" data-allow="' + id + '">' + u.showAnyway + "</button></div>");
            return;
          }
          var M = u.metric[m], Mcap = u.metricCap ? u.metricCap[m] : M.charAt(0).toUpperCase() + M.slice(1), out3 = r.shown < 3, out97 = r.shown > 97, words;
          if (out3 || out97) {
            words = "<strong>" + fill(out3 ? u.below : u.above, { M: Mcap }) + "</strong> " + (out3 ? u.belowWhy : u.aboveWhy);
          } else {
            words = "<strong>" + fill(u.pctFor, { ord: ord(r.shown), n: r.shown, m: M, M: Mcap }) + "</strong> " + fill(u.inside[m], { sex: u.sexWord[sex], p: r.shown, q: 100 - r.shown });
          }
          html.push('<p class="gp-says' + (m === active ? " is-active" : "") + '">' + words + "</p>");
          if (m === active) {
            var a = ageText(cAge.day, false), v = shown(m, values[m]);
            dot = { day: cAge.day, y: toDisplay(m, values[m]), label: a + " · " + v, aria: fill(u.dotAria, { v: v, a: ageText(cAge.day, true), p: out3 ? u.outLow : out97 ? u.outHigh : fill(u.pctWord, { ord: ord(r.shown), n: r.shown }) }) };
          }
        });
        if (cAge.corrected && cAge.toTerm) html.push('<p class="gp-note">' + fill(u.atBirth, { e: earlyText, t: ageText(cAge.toTerm, true) }) + "</p>");
        else if (cAge.corrected) html.push('<p class="gp-note">' + fill(u.corrected, { c: ageText(cAge.day, true), k: ageText(age.chrono, true), e: earlyText }) + "</p>");
      }
      if (!cAge.corrected && cAge.early > 0 && cAge.early < PRETERM) html.push('<p class="gp-note">' + fill(u.notCorrected, { e: ageText(cAge.early, true) }) + "</p>");
    }
    var fields = ["gp-weight", "gpWoz", "gp-length", "gp-head"].concat(mode === "age" ? ["gpAgeN"] : []);
    if (u.notNumber && fields.some(badNum)) { if (!dot) html = []; html.unshift('<p class="mt-empty">' + u.notNumber + "</p>"); }
    out.innerHTML = html.join("");
    draw(active, sex || "girls", dot);
  }

  function convert(to) { // keep what is typed when the units switch
    if (to === units) return;
    var w = readValue("weight"), l = readValue("length"), h = readValue("head"), ids = ["gp-weight", "gpWoz", "gp-length", "gp-head"];
    if (!held) held = { units: units, raw: ids.map(function (id) { return $(id).value; }), v: { weight: w, length: l, head: h } };
    units = to;
    if (held.units === to) { ids.forEach(function (id, i) { $(id).value = held.raw[i]; }); held = null; return; }
    function put(id, v) { $(id).value = v == null ? "" : String(Math.round(v * 10) / 10); }
    if (w != null) {
      if (units === "us") { var oz = w / KG_LB * 16, lb = Math.floor(oz / 16 + 1e-9); put("gp-weight", lb); put("gpWoz", oz - lb * 16); }
      else { $("gp-weight").value = String(Math.round(w * 100) / 100); $("gpWoz").value = ""; }
    }
    put("gp-length", l == null ? null : units === "us" ? l / IN : l);
    put("gp-head", h == null ? null : units === "us" ? h / IN : h);
  }
  function press(group, attr, value) { form.querySelectorAll("[" + attr + "]").forEach(function (b) { if (b.closest(group)) b.setAttribute("aria-pressed", String(b.getAttribute(attr) === value)); }); }

  form.addEventListener("input", function (e) {
    if (/^gp(-weight|Woz|-length|-head)$/.test(e.target.id)) held = null;
    render();
  });
  form.addEventListener("change", function (e) { if (e.target.type !== "text") render(); }); // text fields already render on input; a re-render on blur would swallow the tap that caused it
  form.addEventListener("click", function (e) {
    var b = e.target.closest("button");
    if (!b) return;
    if (b.hasAttribute("data-mode")) { mode = b.getAttribute("data-mode"); press(".gp-seg", "data-mode", mode); }
    if (b.hasAttribute("data-units")) { convert(b.getAttribute("data-units")); press(".gp-units", "data-units", units); }
    render();
  });
  tabs.addEventListener("click", function (e) { var b = e.target.closest("[data-tab]"); if (b) { active = b.getAttribute("data-tab"); render(); } });
  out.addEventListener("click", function (e) { var b = e.target.closest("[data-allow]"); if (b) { allowed[b.getAttribute("data-allow")] = true; render(); } });
  $("gpMeasured").value = today();
  $("gpMeasured").max = $("gpBorn").max = today();
  press(".gp-units", "data-units", units);
  var lastW = 0;
  root.addEventListener("resize", function () { if (chart.clientWidth !== lastW) { lastW = chart.clientWidth; render(); } });
  render();
})(typeof window !== "undefined" ? window : globalThis);
