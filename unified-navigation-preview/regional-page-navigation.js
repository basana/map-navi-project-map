(() => {
  const labels = {
    de: ['Über mich', 'Zur Karte'], en: ['About me', 'To the map'],
    ru: ['Обо мне', 'К карте'], fr: ['À propos de moi', 'Voir la carte'],
    nl: ['Over mij', 'Naar de kaart'], sv: ['Om mig', 'Till kartan'],
    zh: ['关于我', '查看地图'], he: ['עליי', 'למפה'],
  };
  window.regionalPageLabels = language => labels[language] || labels.en;

  window.installRegionalMapShortcut = ({ language, splash, visibleMap, openMap }) => {
    const button = document.createElement('button');
    button.type = 'button';
    button.className = 'regional-map-shortcut';
    const icon = document.createElement('span');
    icon.className = 'regional-map-icon';
    icon.setAttribute('aria-hidden', 'true');
    icon.textContent = '🗺';
    const caption = document.createElement('span');
    button.append(icon, caption);
    document.body.append(button);

    function refresh() {
      caption.textContent = window.regionalPageLabels(language())[1];
      button.setAttribute('aria-label', caption.textContent);
      const map = visibleMap();
      const bounds = map?.getBoundingClientRect();
      const visibleHeight = bounds ? Math.min(bounds.bottom, innerHeight) - Math.max(bounds.top, 0) : 0;
      button.hidden = splash.hidden && !!bounds && visibleHeight >= Math.min(bounds.height * .6, 250);
    }

    button.addEventListener('click', () => {
      if (!splash.hidden) splash.querySelector('.splash-enter').click();
      const map = openMap();
      if (!map) return;
      const heading = map.parentElement.querySelector('.standard-search') || map;
      heading.scrollIntoView({ block: 'start' });
      map.focus({ preventScroll: true });
      refresh();
    });
    window.addEventListener('scroll', refresh, { passive: true });
    window.addEventListener('resize', refresh);
    refresh();
    return refresh;
  };
})();
