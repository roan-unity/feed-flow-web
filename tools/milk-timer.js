/* Feed Flow milk timer. Reads the times from the JSON in the page (built from scripts/tools/milk-times.json).
 * Nothing is stored or sent anywhere: no cookie, no storage, no request. */
(function (root) {
  // The sums, on their own so scripts/tools/test_milk_timer.py can run them without a page.
  function addMonths(d, n) { // January 31 plus one month is the last day of February, never March 3
    var e = new Date(d), dom = e.getDate();
    e.setDate(1); e.setMonth(e.getMonth() + n);
    e.setDate(Math.min(dom, new Date(e.getFullYear(), e.getMonth() + 1, 0).getDate()));
    return e;
  }
  function addTime(made, n, unit) {
    var d = new Date(made);
    if (unit === "hours") d.setTime(d.getTime() + n * 36e5);
    else if (unit === "days") d.setDate(d.getDate() + n);
    else if (unit === "weeks") d.setDate(d.getDate() + 7 * n);
    else if (unit === "months") return addMonths(made, n);
    return d;
  }
  function spanParts(e, now) { // 14 days or more: [months, weeks, days left over]
    var mo = Math.max(0, (e.getFullYear() - now.getFullYear()) * 12 + e.getMonth() - now.getMonth());
    if (mo > 0 && addMonths(now, mo) - e >= 6e4) mo--; // under a minute short still reads as the whole month
    var rest = Math.max(0, Math.floor((e - addMonths(now, mo) + 6e4) / 864e5));
    return [mo, Math.floor(rest / 7), rest % 7];
  }
  function needsDate(n, unit) { return unit === "days" || unit === "weeks" || unit === "months" || (unit === "hours" && n >= 24); }
  root.FFMilk = { addTime: addTime, spanParts: spanParts, needsDate: needsDate };

  var document = root.document, el = document && document.getElementById("mtData");
  if (!el) return;
  var data = JSON.parse(el.textContent), u = data.ui;
  var form = document.getElementById("mtForm"), out = document.getElementById("mtResult");
  var timeInput = document.getElementById("mtTime"), nowBtn = document.getElementById("mtNow");
  var langs = navigator.languages && navigator.languages.length ? navigator.languages : [navigator.language || ""];
  var loc = langs.filter(function (l) { return l.slice(0, 2) === u.lang; })[0] || u.locale;
  var region = "US", milk = null, place = null, made = null, useNow = false;
  langs.some(function (l) { var r = (l.split("-")[1] || "").toUpperCase(); if (r) { region = r === "GB" || r === "UK" ? "UK" : "US"; return true; } });

  function $(id) { return document.getElementById(id); }
  function esc(s) { return String(s).replace(/[&<>"]/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]; }); }
  function rows() { return data.rows.filter(function (r) { return r.m === milk && r.p === place; }); }
  function clock(d) { return d.toLocaleTimeString(loc, { hour: "numeric", minute: "2-digit" }); }
  function longDate(d) { return d.toLocaleDateString(loc, { day: "numeric", month: "long", year: "numeric" }); }
  function day(d, now) {
    var a = new Date(d), b = new Date(now); a.setHours(0, 0, 0, 0); b.setHours(0, 0, 0, 0);
    var n = Math.round((a - b) / 864e5);
    return n === 0 ? "" : n === 1 ? u.tomorrow : n === -1 ? u.yesterday : d.toLocaleDateString(loc, { weekday: "long", day: "numeric", month: "long" });
  }
  function end(r) { return addTime(made, r.n, r.u); }
  function long(r) { return r.u === "days" || r.u === "weeks" || r.u === "months"; }
  function clockDay(d, now) { var x = day(d, now); return clock(d) + (x ? " " + x : ""); }
  function unit(n, k) { return n + " " + u.unit[k][n === 1 ? 0 : 1]; }
  function left(e, now) { // under 14 days: days and hours; from 14 days: months and weeks (weeks and days before the first month)
    var ms = e - now, m = Math.floor(ms / 6e4), h = Math.floor(m / 60), dd = Math.floor(ms / 864e5), t;
    if (dd >= 14) {
      var s = spanParts(e, now), parts = [];
      if (s[0] > 0) { parts.push(unit(s[0], "mo")); if (s[1]) parts.push(unit(s[1], "w")); }
      else { parts.push(unit(s[1], "w")); if (s[2]) parts.push(unit(s[2], "d")); }
      t = parts.join(" ");
    } else if (dd >= 1) {
      t = unit(dd, "d") + (h % 24 ? " " + (h % 24) + " h" : "");
    } else if (h >= 1) {
      return u.hLeft.replace("{h}", h).replace("{m}", m % 60);
    } else return u.mLeft.replace("{m}", Math.max(m, 1));
    return u.tLeft.replace("{t}", t);
  }
  function when(r, now) {
    if (r.k === "none") return "";
    if (r.k === "now") return u.straightAway;
    var e = end(r);
    if (r.u === "months") return longDate(e);
    var dd = day(e, now);
    return clock(e) + (dd ? ", " + dd : "");
  }
  function who(r) { return '<a href="' + esc(r.url) + '" target="_blank" rel="noopener">' + r.a + "</a>"; }

  function setupPlaces() {
    var any = false;
    form.querySelectorAll("[data-for]").forEach(function (el) {
      var ok = milk && el.getAttribute("data-for").split(" ").indexOf(milk) >= 0;
      el.hidden = !ok; any = any || ok;
      if (!ok) el.querySelector("input").checked = false;
    });
    $("mtPlaceHint").hidden = any;
    $("mtPlaceLegend").textContent = milk === "started" ? u.whatIn : u.where;
    var note = $("mtPlaceNote"); note.hidden = !u.placeNote[milk]; note.textContent = u.placeNote[milk] || "";
    var c = form.querySelector('input[name="place"]:checked'); place = c ? c.value : null;
  }
  function setupWhen() {
    var key = milk && place ? milk + "-" + place : milk || "";
    $("mtWhenLegend").textContent = u.whenQ[key] || u.whenQ[milk] || u.when;
    var note = $("mtWhenNote"); note.hidden = !u.whenNote[key]; note.textContent = u.whenNote[key] || "";
    var rs = rows(), type = rs.some(function (r) { return needsDate(r.n, r.u); }) ? "datetime-local" : "time";
    if (timeInput.type !== type) { timeInput.type = type; timeInput.value = ""; if (!useNow) made = null; }
  }

  function render() {
    var now = new Date(), rs = rows();
    if (!milk || !place || !made || !rs.length) {
      out.innerHTML = '<p class="mt-empty">' + esc(milk && place ? u.pickTime : u.empty) + "</p>";
      return;
    }
    if (useNow) made = now;
    var lead = rs.filter(function (r) { return r.r === region && r.k !== "none"; }), note = "";
    if (!lead.length) {
      lead = rs.filter(function (r) { return r.k !== "none"; });
      note = u.fallback[milk + "-" + place] || u.fallback[milk] || u.fallback.other;
    }
    var h = lead[0], html = "";
    if (h.k === "now") {
      html += '<p class="mt-hero"><strong class="mt-time">' + esc(u.straightAway) + "</strong></p>";
    } else {
      var e = end(h), total = e - made, gone = Math.min(Math.max((now - made) / total, 0), 1), past = now >= e;
      var big = h.u === "months" ? longDate(e) : clock(e), dd = h.u === "months" ? "" : day(e, now);
      html += '<p class="mt-hero"><span class="mt-verb">' + esc(u.verb[h.k]) + '</span> <strong class="mt-time' + (h.u === "months" ? " is-date" : "") + '">' + esc(big) + "</strong>" + (dd ? ' <span class="mt-day">' + esc(dd) + "</span>" : "") + "</p>";
      html += '<p class="mt-who">' + who(h) + ": " + esc(h.l) + "</p>";
      var pct = (gone * 100).toFixed(2) + "%", status = past ? u.past[h.a] : left(e, now);
      // The CDC's 6 freezer months are its "best" time, not its limit: until its 12 months end, say so.
      if (past && h.k === "best" && u.pastBest && rs.some(function (r) { return r.a === h.a && r.k === "acceptable" && now < end(r); })) status = u.pastBest;
      html += '<div class="mt-bar' + (past ? " is-past" : "") + '" role="img" aria-label="' + esc(status) + '"><span class="mt-fill" style="left:' + pct + '">' + (past || gone > .75 ? "" : "<span>" + esc(u.timeLeft) + "</span>") + '</span><span class="mt-now' + (gone < .1 ? " is-start" : gone > .9 ? " is-end" : "") + '" style="left:' + pct + '"><span>' + esc(u.now) + "</span></span></div>";
      html += '<div class="mt-ends"><span>' + esc(u.from) + " " + esc(long(h) ? d2(made) : clockDay(made, now)) + "</span><span>" + esc(h.u === "months" ? big : long(h) ? d2(e) : clockDay(e, now)) + "</span></div>";
      html += '<p class="mt-left">' + esc(status) + "</p>";
    }
    if (h.k === "now") html += '<p class="mt-who">' + who(h) + ": " + esc(h.l) + "</p>";
    if (u.extra && u.extra[milk]) html += '<p class="mt-fallback">' + esc(u.extra[milk]) + "</p>";
    if (note) html += '<p class="mt-fallback">' + esc(note) + "</p>";
    var order = rs.slice().sort(function (a, b) { return (a.r === region ? 0 : 1) - (b.r === region ? 0 : 1); });
    html += '<h3 class="mt-all-h">' + esc(rs.length > 1 ? u.allTimes : u.oneTime) + '</h3><ul class="mt-rows">';
    order.forEach(function (r) {
      html += '<li><p class="mt-row-top"><span>' + who(r) + " <span class=\"mt-reg\">(" + esc(u.regions[r.r]) + ")</span>: " + esc(r.l) + "</span>" +
        (r.k === "none" ? "" : '<strong>' + esc(when(r, now)) + "</strong>") + "</p>" +
        (r.q ? '<p class="mt-quote"><q lang="en">' + esc(r.q) + "</q>" + (u.quoteNote ? " <span>" + esc(u.quoteNote) + "</span>" : "") + "</p>" : "") + "</li>";
    });
    out.innerHTML = html + "</ul>";
  }
  function d2(d) { return d.toLocaleDateString(loc, { day: "numeric", month: "short" }) + " " + clock(d); }

  form.addEventListener("change", function (ev) {
    var t = ev.target;
    if (t.name === "milk") { milk = t.value; setupPlaces(); setupWhen(); }
    if (t.name === "place") { place = t.value; setupWhen(); }
    render();
  });
  nowBtn.addEventListener("click", function () {
    useNow = true; made = new Date(); timeInput.value = ""; nowBtn.setAttribute("aria-pressed", "true"); render();
  });
  timeInput.addEventListener("input", function () {
    var v = timeInput.value, now = new Date();
    if (!v) return;
    useNow = false; nowBtn.setAttribute("aria-pressed", "false");
    if (timeInput.type === "time") {
      var p = v.split(":"); made = new Date(now); made.setHours(+p[0], +p[1], 0, 0);
      if (made - now > 6e4) made.setDate(made.getDate() - 1);
    } else {
      made = new Date(v);
      if (isNaN(made)) made = null; else if (made > now) made = now;
    }
    render();
  });
  document.querySelectorAll(".mt-region button").forEach(function (b) {
    b.setAttribute("aria-pressed", String(b.value === region));
    b.addEventListener("click", function () {
      region = b.value;
      document.querySelectorAll(".mt-region button").forEach(function (x) { x.setAttribute("aria-pressed", String(x === b)); });
      render();
    });
  });
  setInterval(function () { if (made && !document.hidden) render(); }, 15000);
  document.addEventListener("visibilitychange", function () { if (!document.hidden) render(); });
  setupPlaces(); setupWhen(); render();
})(typeof window !== "undefined" ? window : globalThis);
