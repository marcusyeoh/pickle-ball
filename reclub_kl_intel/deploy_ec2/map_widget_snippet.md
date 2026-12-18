# Adding the Geo Map & Sub-Area Heatmap to `/market_insights`

`export_market_json.py` now adds two ready-to-render fields to `market_insights_data.json` without breaking any existing `meta`, `summary`, or `meets` fields:

1. `data.geo_venues` — one object per active venue with `latitude`, `longitude`, `meet_count`, `median_rm_hr`, `median_fee_myr`, `median_play_rm_hr`, `avg_fill_rate`, and `sample_meets[]`.
2. `data.area_time_heatmap` — `{ columns, rows }` for the top 18 sub-areas across `Weekday/Weekend × Morning/Afternoon/Evening`.

## Drop-in Leaflet Map Snippet (Vanilla / React `useEffect`)

Include Leaflet in `market_insights.html`:

```html
<link rel="stylesheet" href="https://unpkg.com/leaflet@1.9.4/dist/leaflet.css" />
<script src="https://unpkg.com/leaflet@1.9.4/dist/leaflet.js"></script>
```

Mount inside a `<div id="kl-geo-map" style="height:440px;border-radius:12px;"></div>`:

```js
function renderKLGeoMap(geoVenues, onVenueSelect) {
  const el = document.getElementById("kl-geo-map");
  if (!el || typeof L === "undefined") return;

  const map = L.map(el, { preferCanvas: true }).setView([3.115, 101.645], 11);
  L.tileLayer("https://{s}.basemaps.cartocdn.com/dark_all/{z}/{x}/{y}{r}.png", {
    attribution: "&copy; OpenStreetMap &copy; CARTO",
    maxZoom: 18,
  }).addTo(map);

  const colorFor = (r) => (r == null ? "#64748b" : r < 8 ? "#22c55e" : r < 11 ? "#f59e0b" : "#ef4444");

  geoVenues.forEach((v) => {
    if (v.latitude == null || v.longitude == null) return;
    const c = colorFor(v.median_rm_hr);
    const marker = L.circleMarker([v.latitude, v.longitude], {
      radius: Math.min(22, 6 + Math.sqrt(v.meet_count) * 3.1),
      color: c,
      fillColor: c,
      fillOpacity: 0.55,
      weight: v.coord_source === "venue_gps" ? 2 : 1,
    }).addTo(map);

    marker.bindTooltip(`${v.venue_name} (${v.meet_count} games · RM ${v.median_rm_hr ?? "—"}/hr)`);
    marker.on("click", () => onVenueSelect && onVenueSelect(v.venue_name));
  });

  return map;
}
```
