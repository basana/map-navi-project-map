/* Regional adapter for the STANDARD NAVI map in turret-tales-preview index.html.
   Regional pages own their routes, station markers, POI data and detail actions. */
(() => {
  const { distanceMeters, bearingCompass, formatDistance, buildPoiLayer } = window.StandardMap;
  const labels = {
    en: ['Search places', 'Find', 'Follow', 'Free view', 'Pharmacy', 'Toilets', 'Reset', 'Points of interest', 'Details', 'Save position', 'Remove saved position', 'Location unavailable', 'No matching place', 'Locating…'],
    de: ['Ort suchen', 'Suchen', 'Folgen', 'Freie Karte', 'Apotheken', 'Toiletten', 'Karte zurücksetzen', 'Orte', 'Details', 'Position speichern', 'Gespeicherte Position löschen', 'Standort nicht verfügbar', 'Kein Ort gefunden', 'Standortsuche…'],
    ru: ['Найти место', 'Найти', 'Следовать', 'Свободный режим', 'Аптеки', 'Туалеты', 'Сброс карты', 'Места на карте', 'Подробнее', 'Сохранить позицию', 'Удалить сохранённую позицию', 'Геопозиция недоступна', 'Место не найдено', 'Поиск геопозиции…'],
    fr: ['Rechercher un lieu', 'Rechercher', 'Suivre', 'Vue libre', 'Pharmacies', 'Toilettes', 'Réinitialiser', 'Lieux', 'Détails', 'Enregistrer la position', 'Effacer la position', 'Position indisponible', 'Aucun lieu trouvé', 'Localisation…'],
    nl: ['Plaats zoeken', 'Zoeken', 'Volgen', 'Vrije kaart', 'Apotheken', 'Toiletten', 'Kaart herstellen', 'Plaatsen', 'Details', 'Positie opslaan', 'Positie wissen', 'Locatie niet beschikbaar', 'Geen plaats gevonden', 'Locatie bepalen…'],
    sv: ['Sök plats', 'Sök', 'Följ', 'Fri vy', 'Apotek', 'Toaletter', 'Återställ', 'Platser', 'Detaljer', 'Spara position', 'Ta bort position', 'Position ej tillgänglig', 'Ingen plats hittades', 'Söker position…'],
    zh: ['搜索地点', '搜索', '跟随', '自由浏览', '药店', '洗手间', '重置地图', '地点', '详情', '保存位置', '删除位置', '无法获取位置', '未找到地点', '定位中…'],
    he: ['חיפוש מקום', 'חיפוש', 'מעקב', 'תצוגה חופשית', 'בתי מרקחת', 'שירותים', 'איפוס מפה', 'מקומות', 'פרטים', 'שמירת מיקום', 'מחיקת מיקום', 'המיקום לא זמין', 'לא נמצא מקום', 'איתור מיקום…'],
  };
  const gpsLabels = {
    en: ['Enable GPS', 'Allow location access to see your position and distances.', 'GPS on', 'Location access is blocked. Allow it in your browser settings, then try again.'],
    de: ['GPS aktivieren', 'Erlauben Sie den Standortzugriff, um Ihre Position und Entfernungen zu sehen.', 'GPS an', 'Der Standortzugriff ist gesperrt. Erlauben Sie ihn in den Browsereinstellungen und versuchen Sie es erneut.'],
    ru: ['Включить GPS', 'Разрешите доступ к геопозиции, чтобы видеть своё местоположение и расстояния.', 'GPS включён', 'Доступ к геопозиции заблокирован. Разрешите его в настройках браузера и повторите попытку.'],
    fr: ['Activer le GPS', 'Autorisez la localisation pour voir votre position et les distances.', 'GPS actif', 'Autorisez la localisation dans les réglages du navigateur, puis réessayez.'],
    nl: ['GPS inschakelen', 'Sta locatie toe om je positie en afstanden te zien.', 'GPS aan', 'Sta locatie toe in de browserinstellingen en probeer het opnieuw.'],
    sv: ['Aktivera GPS', 'Tillåt platsåtkomst för att se din position och avstånden.', 'GPS på', 'Tillåt platsåtkomst i webbläsarens inställningar och försök igen.'],
    zh: ['开启 GPS', '允许定位以查看您的位置和距离。', 'GPS 已开启', '请在浏览器设置中允许定位，然后重试。'],
    he: ['הפעלת GPS', 'אפשרו גישה למיקום כדי לראות את המיקום והמרחקים.', 'GPS מופעל', 'אפשרו גישה למיקום בהגדרות הדפדפן ונסו שוב.'],
  };
  let activeStop;
  let nextId = 0;
  window.stopStandardNavigation = () => activeStop?.();
  window.addEventListener('pagehide', window.stopStandardNavigation);

  window.mountStandardNavigation = (map, config) => {
    const box = map.getContainer();
    const search = document.createElement('form');
    search.className = 'standard-search';
    search.setAttribute('role', 'search');
    const input = document.createElement('input');
    input.type = 'search';
    input.autocomplete = 'off';
    const list = document.createElement('datalist');
    list.id = 'standard-places-' + (++nextId);
    input.setAttribute('list', list.id);
    const submit = document.createElement('button');
    submit.type = 'submit';
    search.append(input, list, submit);

    const toolbar = document.createElement('div');
    toolbar.className = 'standard-map-controls';
    const actions = document.createElement('div');
    actions.className = 'standard-actions';
    const status = document.createElement('p');
    status.className = 'standard-status';
    status.setAttribute('role', 'status');
    const serviceNote = document.createElement('p');
    serviceNote.className = 'standard-status';
    serviceNote.hidden = true;
    const rail = document.createElement('ul');
    rail.className = 'standard-poi-rail';
    const followGroup = document.createElement('div');
    followGroup.className = 'standard-follow';
    const serviceGroup = document.createElement('div');
    serviceGroup.className = 'standard-services';
    toolbar.append(followGroup, serviceGroup);
    const gpsHint = document.createElement('p');
    gpsHint.id = 'standard-gps-hint-' + nextId;
    gpsHint.className = 'standard-gps-hint';
    box.before(search, gpsHint, toolbar);
    box.after(status, serviceNote, rail, actions);

    const makeButton = (parent, text, click) => {
      const button = document.createElement('button');
      button.type = 'button';
      button.textContent = text;
      button.addEventListener('click', click);
      parent.append(button);
      return button;
    };
    const label = (button, value) => {
      button.title = value;
      button.setAttribute('aria-label', value);
    };
    const geo = navigator.geolocation;
    let watch = null, user = null, userMarker = null, following = false, programmatic = false;
    let userRequest = 0, service = null, serviceLayer = null, selected = null, target = null;
    let saved = null, savedMarker = null, cards = [];
    let nearestServiceLine = null;
    let message = '';
    const buttonGps = makeButton(followGroup, '', () => watch === null ? start() : stop());
    buttonGps.setAttribute('aria-describedby', gpsHint.id);
    const buttonFollow = makeButton(followGroup, '', () => {
      if (following) {
        leaveFollow();
      } else {
        following = true;
        parkAtUser();
        syncControls();
      }
    });
    const pharmacy = makeButton(serviceGroup, '💊', () => toggleService('pharmacy'));
    pharmacy.className = 'standard-pharmacy';
    const toilets = makeButton(serviceGroup, '🚻', () => toggleService('toilets'));
    toilets.className = 'standard-toilets';
    const reset = makeButton(serviceGroup, '⤢', () => {
      leaveFollow();
      clearService();
      selected = null;
      message = '';
      drawTarget();
      move(config.view);
      refresh();
    });
    reset.className = 'standard-reset';
    const details = makeButton(actions, '', () => selected?.details?.());
    const save = makeButton(actions, '', () => updateSaved({ lat: user[0], lng: user[1], label: 'GPS' }));
    const remove = makeButton(actions, '', () => updateSaved(null));

    if (map.zoomControl) map.zoomControl.remove();
    const zoomControl = L.control.zoom({ position: 'bottomleft' }).addTo(map);
    zoomControl.getContainer().addEventListener('click', event => {
      if (event.target.closest('a')) leaveFollow();
    }, true);
    map.on('dragstart zoomstart', leaveFollow);
    map.on('unload', () => {
      stop();
      [search, gpsHint, toolbar, status, serviceNote, rail, actions].forEach(el => el.remove());
    });
    // The STANDARD NAVI suppresses Follow changes during its own camera moves.
    // These regional camera updates are synchronous, so the guard ends with the move.
    function move(callback) {
      programmatic = true;
      try {
        map.stop();
        callback();
      } finally {
        programmatic = false;
      }
    }

    function leaveFollow() {
      if (!following || programmatic) return;
      following = false;
      syncControls();
    }

    function parkAtUser() {
      if (user) move(() => map.panTo(user, { animate: false }));
    }

    function syncControls() {
      const words = labels[config.language()] || labels.en;
      input.placeholder = words[0];
      input.setAttribute('aria-label', words[0]);
      search.setAttribute('aria-label', words[0]);
      submit.textContent = words[1];
      const gpsWords = gpsLabels[config.language()] || gpsLabels.en;
      buttonGps.textContent = watch === null ? gpsWords[0] : gpsWords[2];
      buttonGps.setAttribute('aria-pressed', String(watch !== null));
      gpsHint.textContent = gpsWords[1];
      gpsHint.hidden = watch !== null || message === 14;
      buttonFollow.hidden = watch === null;
      buttonFollow.textContent = following ? words[2] : words[3] + ' · ' + words[2];
      buttonFollow.setAttribute('aria-pressed', String(following));
      label(pharmacy, words[4]);
      label(toilets, words[5]);
      label(reset, words[6]);
      serviceNote.hidden = !(service && user && nearestServiceLine);
      serviceNote.textContent = ({
        de: 'Gestrichelt: Luftlinie zum nächsten Ort. Öffnungszeiten nicht geprüft.',
        en: 'Dashed line: straight-line distance to the nearest place. Opening hours are not checked.',
        ru: 'Пунктир: по прямой до ближайшего места. Часы работы не проверяются.',
        sv: 'Streckad linje: fågelvägen till närmaste plats. Öppettider kontrolleras inte.',
        fr: 'Pointillés : distance à vol d’oiseau. Horaires non vérifiés.',
        nl: 'Stippellijn: hemelsbreed naar de dichtstbijzijnde plek. Openingstijden zijn niet gecontroleerd.',
        zh: '虚线为到最近地点的直线距离，未核实营业时间。',
        he: 'קו מקווקו: מרחק בקו אווירי למקום הקרוב ביותר. שעות הפתיחה לא נבדקו.',
      })[config.language()] || 'Straight-line distance. Opening hours are not checked.';
      pharmacy.setAttribute('aria-pressed', String(service === 'pharmacy'));
      toilets.setAttribute('aria-pressed', String(service === 'toilets'));
      rail.setAttribute('aria-label', words[7]);
      details.textContent = words[8];
      details.hidden = !selected?.details;
      save.textContent = words[9];
      save.hidden = !user;
      remove.textContent = words[10];
      remove.hidden = !saved;
      status.textContent = message === 14 ? gpsWords[3] : (words[message] || '');
      status.hidden = !status.textContent;
      actions.hidden = details.hidden && save.hidden && remove.hidden;
    }

    function activeItems() {
      const points = service === 'pharmacy' ? config.pharmacies : config.toilets;
      const items = service ? points.map(point => ({ name: point.name, ll: [point.lat, point.lng], address: point.city })) : config.items();
      if (service && user) items.sort((a, b) => distanceMeters(...user, ...a.ll) - distanceMeters(...user, ...b.ll));
      return saved && !service ? [...items, { name: saved.label || (labels[config.language()] || labels.en)[9], ll: [saved.lat, saved.lng] }] : items;
    }

    function refresh() {
      const items = activeItems();
      const names = document.createDocumentFragment();
      const row = document.createDocumentFragment();
      cards = items.map(item => {
        const option = document.createElement('option');
        option.value = item.name;
        names.append(option);
        const li = document.createElement('li');
        row.append(li);
        const card = makeButton(li, item.name, () => focus(item, true));
        if (item.address) {
          const address = document.createElement('span');
          address.textContent = item.address;
          card.append(address);
        }
        const metric = document.createElement('span');
        card.append(metric);
        return { item, card, metric };
      });
      list.replaceChildren(names);
      rail.replaceChildren(row);
      updateMetrics();
      syncControls();
    }

    function isSelected(item) {
      return selected && selected.name === item.name
        && selected.ll[0] === item.ll[0] && selected.ll[1] === item.ll[1];
    }

    function updateMetrics() {
      for (const { item, card, metric } of cards) {
        card.setAttribute('aria-pressed', String(Boolean(isSelected(item))));
        const distance = user ? distanceMeters(...user, ...item.ll) : null;
        const direction = distance > 10 ? ' · ' + bearingCompass(...user, ...item.ll) : '';
        metric.textContent = distance === null ? '' : formatDistance(distance) + direction;
        metric.hidden = distance === null;
      }
    }

    function drawTarget() {
      target?.remove();
      target = selected ? L.circleMarker(selected.ll, {
        radius: 24, color: '#FFD100', weight: 4, fill: false, interactive: false,
      }).addTo(map) : null;
    }

    function focus(item, revealCard = false, includeUser = false) {
      leaveFollow();
      selected = item;
      message = '';
      drawTarget();
      move(() => {
        if (includeUser) map.fitBounds([user, item.ll], { padding: [30, 30], maxZoom: 17, animate: false });
        else map.setView(item.ll, service ? 17 : 16, { animate: false });
      });
      updateMetrics();
      syncControls();
      if (revealCard) {
        const match = cards.find(card => isSelected(card.item));
        if (match) {
          const railBox = rail.getBoundingClientRect();
          const cardBox = match.card.getBoundingClientRect();
          rail.scrollBy({ left: cardBox.left - railBox.left, behavior: 'auto' });
        }
      }
    }

    function clearService() {
      service = null;
      serviceLayer?.remove();
      serviceLayer = null;
      drawNearestServiceLine();
    }

    function toggleService(type) {
      const enable = service !== type;
      clearService();
      selected = null;
      drawTarget();
      if (enable) {
        service = type;
        const isPharmacy = type === 'pharmacy';
        serviceLayer = buildPoiLayer(map, isPharmacy ? config.pharmacies : config.toilets,
          isPharmacy ? '💊' : '🚻', isPharmacy ? 'poi-apotheke' : 'poi-wc',
          point => focus({ name: point.name, ll: [point.lat, point.lng] }, true));
      }
      refresh();
      if (enable && user) focusNearestService();
    }

    function nearest(items) {
      return items.reduce((best, item) => {
        const distance = distanceMeters(...user, ...item.ll);
        return !best || distance < best.distance ? { item, distance } : best;
      }, null);
    }

    function drawNearestServiceLine() {
      const match = user && service ? nearest(activeItems()) : null;
      if (!match) {
        nearestServiceLine?.remove();
        nearestServiceLine = null;
        return;
      }
      const points = [user, match.item.ll];
      if (nearestServiceLine) nearestServiceLine.setLatLngs(points);
      else {
        nearestServiceLine = L.polyline(points, {
          color: '#064eaf', opacity: .95, weight: 5, dashArray: '7 9',
          interactive: false, className: 'standard-service-direction',
        }).addTo(map);
      }
    }

    function focusNearestService() {
      const match = nearest(activeItems());
      if (!match) return;
      refresh();
      drawNearestServiceLine();
      focus(match.item, true, true);
    }

    search.addEventListener('submit', event => {
      event.preventDefault();
      const query = input.value.trim().toLocaleLowerCase();
      if (!query) return;
      const items = activeItems();
      const match = items.find(item => item.name.toLocaleLowerCase() === query)
        || items.find(item => item.name.toLocaleLowerCase().includes(query));
      if (match) focus(match, true);
      else {
        message = 12;
        syncControls();
      }
    });
    input.addEventListener('change', () => {
      const match = activeItems().find(item => item.name === input.value);
      if (match) focus(match, true);
    });

    function drawSaved() {
      savedMarker?.remove();
      savedMarker = saved ? L.marker([saved.lat, saved.lng], {
        icon: L.divIcon({ className: 'standard-saved', html: '📌', iconSize: [26, 26], iconAnchor: [13, 24] }),
      }).addTo(map) : null;
    }

    function updateSaved(position) {
      saved = position;
      try {
        if (position) localStorage.setItem(config.storageKey, JSON.stringify(position));
        else localStorage.removeItem(config.storageKey);
      } catch {}
      drawSaved();
      refresh();
    }

    function stop() {
      userRequest++;
      if (watch !== null) geo.clearWatch(watch);
      watch = null;
      following = false;
      message = '';
      user = null;
      drawNearestServiceLine();
      userMarker?.remove();
      userMarker = null;
      if (activeStop === stop) activeStop = null;
      config.onPosition?.(null);
      updateMetrics();
      syncControls();
    }

    function start() {
      if (!geo) {
        message = 11;
        syncControls();
        return;
      }
      activeStop?.();
      activeStop = stop;
      following = true;
      message = 13;
      const request = ++userRequest;
      watch = geo.watchPosition(position => {
        if (request !== userRequest) return;
        const first = !user;
        user = [position.coords.latitude, position.coords.longitude];
        message = '';
        if (userMarker) userMarker.setLatLng(user);
        else userMarker = L.marker(user, {
          icon: L.divIcon({ className: '', html: '<div class="standard-user-halo"></div>', iconSize: [38, 38], iconAnchor: [19, 19] }),
          zIndexOffset: 1000, interactive: false,
        }).addTo(map);
        // Initial fit and subsequent pan are adapted from the Rhine watch handler.
        if (first && service) focusNearestService();
        else if (following) {
          const match = first && nearest(config.items());
          if (match && match.distance > 2000) {
            // A distant first fix must not take the route out of view.
            leaveFollow();
          } else if (match) {
            move(() => map.fitBounds([user, match.item.ll], { padding: [28, 28], maxZoom: 15, animate: false }));
          } else {
            parkAtUser();
          }
        }
        config.onPosition?.(user);
        drawNearestServiceLine();
        updateMetrics();
        syncControls();
      }, error => {
        if (request !== userRequest) return;
        if (error.code === 1 || !user) stop();
        message = error.code === 1 ? 14 : 11;
        syncControls();
      }, { enableHighAccuracy: true, maximumAge: 10000, timeout: 15000 });
      syncControls();
    }

    try {
      const position = JSON.parse(localStorage.getItem(config.storageKey));
      if (Number.isFinite(position?.lat) && Number.isFinite(position?.lng)) saved = position;
    } catch {}
    drawSaved();
    config.view();
    refresh();
    return { refresh, stop };
  };
})();
