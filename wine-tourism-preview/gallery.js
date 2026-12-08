document.querySelectorAll('.gallery').forEach((gallery) => {
  const track = gallery.querySelector('.track');
  const controls = gallery.querySelector('.controls');
  const reduceMotion = window.matchMedia('(prefers-reduced-motion: reduce)');
  const cards = [...track.children];

  controls.hidden = false;
  controls.querySelectorAll('button').forEach((button) => {
    button.addEventListener('click', () => {
      const current = track.scrollLeft;
      const origin = cards[0].offsetLeft;
      const positions = cards.map((card) => card.offsetLeft - origin);
      const maximum = track.scrollWidth - track.clientWidth;
      const next = button.dataset.step === '1';
      const target = next
        ? positions.find((position) => position > current + 2) ?? maximum
        : positions.findLast((position) => position < current - 2) ?? 0;

      track.scrollTo({
        left: Math.min(target, maximum),
        behavior: reduceMotion.matches ? 'instant' : 'smooth',
      });
    });
  });
});
