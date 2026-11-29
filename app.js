/* US Rat Complaint Atlas — vanilla JS + Leaflet + Leaflet.heat */
(() => {
  const state = {
    meta: null,
    cells: [],
    yearly: {},
    cities: new Set(),
    from: 2000,
    to: 2026,
    excludeProactive: false,
    layer: "heat",
    map: null,
    heat: null,
    bubbles: null,
  };

  const $ = (id) => document.getElementById(id);
  const fmt = (n) => Number(n || 0).toLocaleString("en-US");
  const escapeHtml = (s) => String(s ?? "").replace(/[&<>"']/g, (m) => ({
    "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;",
  }[m]));

  function yearBounds() {
    let lo = 9999, hi = 0;
    state.meta.cities.forEach((c) => {
      const a = Number((c.date_min || "").slice(0, 4));
      const b = Number((c.date_max || "").slice(0, 4));
      if (a > 1900) lo = Math.min(lo, a);
      if (b > 1900) hi = Math.max(hi, b);
    });
    if (lo === 9999) lo = 2000;
    if (!hi) hi = new Date().getUTCFullYear();
    return [lo, hi];
  }

  async function boot() {
    const [meta, cells, yearly] = await Promise.all([
      fetch("data/meta.json", { cache: "no-store" }).then((r) => {
        if (!r.ok) throw new Error(`meta.json ${r.status}`);
        return r.json();
      }),
      fetch("data/cells.json", { cache: "no-store" }).then((r) => {
        if (!r.ok) throw new Error(`cells.json ${r.status}`);
        return r.json();
      }),
      fetch("data/yearly.json", { cache: "no-store" }).then((r) => (r.ok ? r.json() : {})).catch(() => ({})),
    ]);
    state.meta = meta;
    state.cells = cells;
    state.yearly = yearly || {};
    state.cities = new Set(meta.cities.map((c) => c.key));

    const [lo, hi] = yearBounds();
    state.from = lo; state.to = hi;
    $("fromYear").min = $("toYear").min = String(lo);
    $("fromYear").max = $("toYear").max = String(hi);
    $("fromYear").value = String(lo);
    $("toYear").value = String(hi);

    $("method").textContent = meta.method;
    $("caveat").textContent = meta.caveat;
    $("sourceCount").textContent = `(${meta.city_count} cities, ${meta.cities.reduce((n, c) => n + c.datasets.length, 0)} datasets)`;

    buildCityFilter();
    buildCoverage();
    buildSources();
    buildMap();
    bind();
    applyUrl();
    render();
    $("loading").classList.add("hidden");

    const focus = new URLSearchParams(location.search).get("city");
    if (focus) setTimeout(() => zoomCity(focus), 500);
  }

  function buildCityFilter() {
    const box = $("cities");
    box.innerHTML = "";
    state.meta.cities.forEach((c) => {
      const label = document.createElement("label");
      label.className = "city";
      label.innerHTML = `
        <input type="checkbox" checked value="${escapeHtml(c.key)}" />
        <span class="dot" style="background:${c.color}"></span>
        <span class="nm" title="${escapeHtml(c.name)}">${escapeHtml(c.name)}</span>
        <span class="ct">${fmt(c.total_records)}</span>`;
      label.querySelector("input").addEventListener("change", (e) => {
        if (e.target.checked) state.cities.add(c.key);
        else state.cities.delete(c.key);
        render();
      });
      label.addEventListener("dblclick", (e) => {
        e.preventDefault();
        state.cities = new Set([c.key]);
        document.querySelectorAll("#cities input").forEach((i) => (i.checked = i.value === c.key));
        render();
        zoomCity(c.key);
      });
      box.appendChild(label);
    });
  }

  function buildCoverage() {
    const box = $("coverage");
    box.innerHTML = "";
    state.meta.cities.forEach((c) => {
      const el = document.createElement("div");
      el.className = "cov";
      const links = c.datasets.map((d) =>
        `<a href="${escapeHtml(d.url)}" target="_blank" rel="noopener">${escapeHtml(d.name)}</a>`
      ).join("<br>");
      const proactive = c.proactive_records
        ? `<div class="meta">incl. ${fmt(c.proactive_records)} proactive baiting; ${fmt(c.complaint_records)} complaint-oriented</div>`
        : "";
      el.innerHTML = `
        <div class="top2"><span class="nm">${escapeHtml(c.name)}</span><span class="n">${fmt(c.total_records)}</span></div>
        <div class="meta">${escapeHtml(c.date_min || "?")} → ${escapeHtml(c.date_max || "?")} · mapped ${fmt(c.mapped_sample)}</div>
        ${proactive}
        <div class="meta">${links}</div>`;
      box.appendChild(el);
    });
  }

  function buildSources() {
    const rows = state.meta.cities.map((c) => {
      const ds = c.datasets.map((d) =>
        `<a href="${escapeHtml(d.url)}" target="_blank" rel="noopener">${escapeHtml(d.name)}</a>`
      ).join("<br>");
      return `<tr>
        <td><span class="dot" style="background:${c.color}"></span> ${escapeHtml(c.name)}</td>
        <td>${ds}</td>
        <td class="num">${fmt(c.total_records)}</td>
        <td class="num">${escapeHtml(c.date_min || "?")}..${escapeHtml(c.date_max || "?")}</td>
        <td class="note">${escapeHtml(c.notes.join(" "))}</td>
      </tr>`;
    }).join("");
    $("sources").innerHTML = `<table>
      <thead><tr><th>City</th><th>Official dataset</th><th>Records</th><th>Dates</th><th>Note</th></tr></thead>
      <tbody>${rows}</tbody></table>`;
  }

  function buildMap() {
    const map = L.map("map", {
      preferCanvas: true,
      zoomControl: true,
      worldCopyJump: true,
      minZoom: 3,
      zoomSnap: 0.25,
    }).fitBounds([[24.4, -125.0], [49.4, -66.5]], { padding: [8, 8] });

    L.tileLayer("https://server.arcgisonline.com/ArcGIS/rest/services/Canvas/World_Dark_Gray_Base/MapServer/tile/{z}/{y}/{x}", {
      attribution: 'Tiles &copy; <a href="https://www.esri.com/">Esri</a> &mdash; Esri, HERE, Garmin, &copy; OpenStreetMap contributors',
      maxZoom: 16,
    }).addTo(map);
    L.tileLayer("https://server.arcgisonline.com/ArcGIS/rest/services/Canvas/World_Dark_Gray_Reference/MapServer/tile/{z}/{y}/{x}", {
      maxZoom: 16,
      pane: "overlayPane",
    }).addTo(map);

    state.map = map;
    state.bubbles = L.layerGroup().addTo(map);
    if (typeof L.heatLayer === "function") {
      state.heat = L.heatLayer([], {
        radius: 14,
        blur: 18,
        maxZoom: 13,
        minOpacity: 0.18,
        gradient: { 0.2: "#2f4a0e", 0.45: "#7fae1d", 0.68: "#c2f53c", 0.9: "#fff7ae" },
      }).addTo(map);
    } else {
      state.layer = "bubbles";
      $("heatBtn").classList.remove("active");
      $("bubbleBtn").classList.add("active");
    }
    setTimeout(() => map.invalidateSize(), 120);
  }

  function bind() {
    $("allCities").addEventListener("click", () => {
      state.cities = new Set(state.meta.cities.map((c) => c.key));
      document.querySelectorAll("#cities input").forEach((i) => (i.checked = true));
      render();
    });
    $("noCities").addEventListener("click", () => {
      state.cities = new Set();
      document.querySelectorAll("#cities input").forEach((i) => (i.checked = false));
      render();
    });
    $("fromYear").addEventListener("input", (e) => {
      const v = Number(e.target.value);
      if (v > state.to) { state.to = v; $("toYear").value = String(v); }
      state.from = v;
      updateYearLabel();
      debouncedRender();
    });
    $("toYear").addEventListener("input", (e) => {
      const v = Number(e.target.value);
      if (v < state.from) { state.from = v; $("fromYear").value = String(v); }
      state.to = v;
      updateYearLabel();
      debouncedRender();
    });
    $("excludeProactive").addEventListener("change", (e) => {
      state.excludeProactive = e.target.checked;
      render();
    });
    $("heatBtn").addEventListener("click", () => setLayer("heat"));
    $("bubbleBtn").addEventListener("click", () => setLayer("bubbles"));
    $("reset").addEventListener("click", () => {
      state.cities = new Set(state.meta.cities.map((c) => c.key));
      const [lo, hi] = yearBounds();
      state.from = lo; state.to = hi;
      state.excludeProactive = false;
      $("excludeProactive").checked = false;
      $("fromYear").value = String(lo);
      $("toYear").value = String(hi);
      document.querySelectorAll("#cities input").forEach((i) => (i.checked = true));
      updateYearLabel();
      render();
      state.map.fitBounds([[24.4, -125.0], [49.4, -66.5]], { padding: [8, 8] });
    });
    $("csv").addEventListener("click", exportCsv);
  }

  let renderTimer = 0;
  function debouncedRender() {
    clearTimeout(renderTimer);
    renderTimer = setTimeout(render, 140);
  }

  function setLayer(kind) {
    state.layer = kind;
    $("heatBtn").classList.toggle("active", kind === "heat");
    $("bubbleBtn").classList.toggle("active", kind === "bubbles");
    render();
  }

  function updateYearLabel() {
    $("yearLabel").textContent = `${state.from}–${state.to}`;
  }

  function selectedCities() {
    return state.meta.cities.filter((c) => state.cities.has(c.key));
  }

  function baseCells() {
    return state.cells.filter((c) => {
      const city = state.meta.cities[c[3]];
      if (!city || !state.cities.has(city.key)) return false;
      if (state.excludeProactive && c[5] === 1) return false;
      return true;
    });
  }

  function filteredCells() {
    return baseCells().filter((c) => c[4] >= state.from && c[4] <= state.to);
  }

  function render() {
    if (!state.meta) return;
    updateYearLabel();
    const rows = filteredCells();
    const cities = selectedCities();

    const fullRecords = cities.reduce((n, c) => n + c.total_records, 0);
    const complaintRecords = cities.reduce((n, c) => n + c.complaint_records, 0);
    const mapped = rows.reduce((n, c) => n + c[2], 0);

    $("stats").innerHTML = `
      <div><b>${fmt(fullRecords)}</b><span>full records</span></div>
      <div><b>${fmt(complaintRecords)}</b><span>complaint-oriented</span></div>
      <div><b>${cities.length}</b><span>cities selected</span></div>
      <div><b>${fmt(mapped)}</b><span>mapped sample in view</span></div>`;

    $("count").innerHTML = `Showing <b>${fmt(rows.length)}</b> grid cells · <b>${fmt(mapped)}</b> geolocated sample records · <b>${fmt(fullRecords)}</b> full records in the selected cities.`;

    $("legend").innerHTML = cities.map((c) =>
      `<span><i style="background:${c.color}"></i>${escapeHtml(c.short)}</span>`
    ).join("") || `<span>No cities selected</span>`;

    drawYears();
    drawMap(rows, cities);
  }

  function drawYears() {
    const cities = selectedCities();
    const exact = cities.length > 0 && cities.every((c) =>
      state.yearly[c.key] && Object.keys(state.yearly[c.key]).length);
    const years = {};
    const proactiveBal = state.yearly._bal_proactive || {};
    if (exact) {
      cities.forEach((c) => {
        Object.entries(state.yearly[c.key]).forEach(([y, n]) => {
          const yy = Number(y);
          if (yy <= 1900) return;
          let v = Number(n);
          if (state.excludeProactive && c.key === "bal") {
            v = Math.max(0, v - Number(proactiveBal[y] || 0));
          }
          years[yy] = (years[yy] || 0) + v;
        });
      });
    } else {
      baseCells().forEach((c) => {
        if (c[4] > 0) years[c[4]] = (years[c[4]] || 0) + c[2];
      });
    }
    $("yearTitle").textContent = exact
      ? (state.excludeProactive ? "Complaint-oriented by year" : "Full records by year")
      : "Mapped sample by year";
    $("yearNote").textContent = exact
      ? (state.excludeProactive
        ? "Official counts minus Baltimore's proactive rat-baiting work orders. Click a bar to isolate that year."
        : "Exact official counts by complaint year. Click a bar to isolate that year.")
      : "Bars show the geolocated sample in view. Click a bar to isolate that year.";
    const [lo, hi] = yearBounds();
    const max = Math.max(1, ...Object.values(years));
    const box = $("years");
    box.innerHTML = "";
    for (let y = lo; y <= hi; y++) {
      const n = years[y] || 0;
      const bar = document.createElement("div");
      bar.className = "bar" + (y >= state.from && y <= state.to ? " sel" : "");
      bar.title = exact ? `${y}: ${fmt(n)} full records` : `${y}: ${fmt(n)} mapped records`;
      bar.innerHTML = `<i style="height:${Math.max(1, (n / max) * 100)}%"></i>`;
      bar.addEventListener("click", () => {
        state.from = state.to = y;
        $("fromYear").value = String(y);
        $("toYear").value = String(y);
        render();
      });
      box.appendChild(bar);
    }
    const axis = $("yearaxis");
    axis.innerHTML = `<span>${lo}</span><span>${Math.round((lo + hi) / 2)}</span><span>${hi}</span>`;
  }

  function popupFor(cell, city) {
    const kind = cell[5] === 1 ? "proactive baiting" : "service request";
    return `<strong>${escapeHtml(city.name)}</strong><br>` +
      `${cell[4]} · ${fmt(cell[2])} record${cell[2] === 1 ? "" : "s"} in this ~110 m cell<br>` +
      `<span style="color:#8b938a">${kind} · source: official 311 feed</span>`;
  }

  function drawMap(rows, cities) {
    if (!state.map) return;
    if (state.layer === "heat" && state.heat) {
      if (state.bubbles) state.map.removeLayer(state.bubbles);
      if (!state.map.hasLayer(state.heat)) state.heat.addTo(state.map);
      const pts = rows.map((c) => [c[0], c[1], Math.min(1, Math.log2(c[2] + 1) / 5.5)]);
      state.heat.setLatLngs(pts);
      return;
    }
    if (state.heat && state.map.hasLayer(state.heat)) state.map.removeLayer(state.heat);
    if (state.bubbles && !state.map.hasLayer(state.bubbles)) state.bubbles.addTo(state.map);
    state.bubbles.clearLayers();
    const canvas = L.canvas({ padding: 0.35 });
    const sorted = rows.slice().sort((a, b) => b[2] - a[2]).slice(0, 26000);
    sorted.forEach((c) => {
      const city = state.meta.cities[c[3]];
      if (!city) return;
      const m = L.circleMarker([c[0], c[1]], {
        renderer: canvas,
        radius: Math.min(15, 2 + Math.sqrt(c[2]) * 1.65),
        weight: 0,
        fillColor: c[5] === 1 ? "#8fb62a" : city.color,
        fillOpacity: 0.62,
      });
      m.bindPopup(popupFor(c, city));
      m.addTo(state.bubbles);
    });
  }

  function zoomCity(key) {
    const city = state.meta.cities.find((c) => c.key === key);
    if (!city) return;
    const pts = state.cells.filter((c) => c[3] === city.index);
    if (!pts.length) return;
    const b = L.latLngBounds(pts.map((c) => [c[0], c[1]]));
    state.map.fitBounds(b.pad(0.12), { maxZoom: 12 });
  }

  function exportCsv() {
    const rows = filteredCells();
    const head = ["city", "year", "lat", "lon", "records", "record_type"];
    const lines = [head.join(",")];
    rows.forEach((c) => {
      const city = state.meta.cities[c[3]];
      const kind = c[5] === 1 ? "proactive baiting" : "service request";
      lines.push([city.name, c[4], c[0], c[1], c[2], kind].map(csvCell).join(","));
    });
    const blob = new Blob([lines.join("\n")], { type: "text/csv;charset=utf-8" });
    const a = document.createElement("a");
    a.href = URL.createObjectURL(blob);
    a.download = `rat-atlas-${state.from}-${state.to}.csv`;
    a.click();
    URL.revokeObjectURL(a.href);
  }

  const csvCell = (v) => {
    const s = String(v ?? "");
    return /[",\n]/.test(s) ? `"${s.replaceAll('"', '""')}"` : s;
  };

  function applyUrl() {
    const p = new URLSearchParams(location.search);
    const city = p.get("city");
    if (city && state.meta.cities.some((c) => c.key === city)) {
      state.cities = new Set([city]);
      document.querySelectorAll("#cities input").forEach((i) => (i.checked = i.value === city));
    }
    const f = Number(p.get("from")), t = Number(p.get("to"));
    if (f > 1900) state.from = f;
    if (t > 1900) state.to = t;
    if (state.from > state.to) [state.from, state.to] = [state.to, state.from];
    $("fromYear").value = String(state.from);
    $("toYear").value = String(state.to);
  }

  boot().catch((e) => {
    const box = $("loading");
    if (box) {
      box.classList.remove("hidden");
      box.textContent = `Failed to load atlas data: ${e.message}`;
    }
    console.warn(e);
  });
})();
