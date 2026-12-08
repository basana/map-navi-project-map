// From basana/turret-tales-preview index.html @ 595f8df38df4e36db2f61e3002aed0528803b0ad.
window.StandardMap = (() => {
function distanceMeters(lat1, lng1, lat2, lng2) {
  const R = 6371000;
  const toRad = (d) => d * Math.PI / 180;
  const dLat = toRad(lat2 - lat1);
  const dLng = toRad(lng2 - lng1);
  const a = Math.sin(dLat / 2) ** 2 +
    Math.cos(toRad(lat1)) * Math.cos(toRad(lat2)) * Math.sin(dLng / 2) ** 2;
  return R * 2 * Math.atan2(Math.sqrt(a), Math.sqrt(1 - a));
}

function bearingCompass(lat1, lng1, lat2, lng2) {
  const toRad = (d) => d * Math.PI / 180, toDeg = (r) => r * 180 / Math.PI;
  const y = Math.sin(toRad(lng2 - lng1)) * Math.cos(toRad(lat2));
  const x = Math.cos(toRad(lat1)) * Math.sin(toRad(lat2)) -
    Math.sin(toRad(lat1)) * Math.cos(toRad(lat2)) * Math.cos(toRad(lng2 - lng1));
  const deg = (toDeg(Math.atan2(y, x)) + 360) % 360;
  const dirs = ['N', 'NE', 'E', 'SE', 'S', 'SW', 'W', 'NW'];
  return dirs[Math.round(deg / 45) % 8];
}

function formatDistance(d) {
  // Englisch (USA, Kanada, Großbritannien): Fuß und Meilen. Sonst Meter und Kilometer.
  if (typeof lang !== 'undefined' && lang === 'en') {
    const ft = d * 3.28084;
    return ft < 1000 ? `≈ ${Math.round(ft / 10) * 10} ft` : `≈ ${(d / 1609.34).toFixed(1)} mi`;
  }
  return d < 1000 ? `≈ ${Math.round(d / 10) * 10} m` : `≈ ${(d / 1000).toFixed(1)} km`;
}

function buildPoiLayer(mapObj, data, emoji, cssClass, select) {
  const lg = L.layerGroup();
  data.forEach(p => {
    const ic = L.divIcon({ className: '', html: `<div class="poi-marker ${cssClass}">${emoji}</div>`, iconSize: [40, 40], iconAnchor: [20, 20] });
    const m = L.marker([p.lat, p.lng], { icon: ic, zIndexOffset: 500 }).bindTooltip(p.city ? `${p.name} · ${p.city}` : p.name).addTo(lg);
    m.on('click', () => {
      select(p);
    });
  });
  lg.addTo(mapObj);
  return lg;
}

return { distanceMeters, bearingCompass, formatDistance, buildPoiLayer };
})();
