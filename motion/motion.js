function resetPressedLogos() {
  document.querySelectorAll('.symbol.pressed').forEach(link => link.classList.remove('pressed'));
}
window.addEventListener('pageshow', resetPressedLogos);
window.addEventListener('pagehide', resetPressedLogos);

document.querySelectorAll('.symbol').forEach(link => {
  link.addEventListener('click', event => {
    if (event.defaultPrevented || event.button || event.metaKey || event.ctrlKey ||
        event.shiftKey || event.altKey || matchMedia('(prefers-reduced-motion: reduce)').matches ||
        !link.animate) return;
    event.preventDefault();
    if (link.classList.contains('pressed')) return;
    const art = link.querySelector('svg, img');
    let finished = false;
    const go = () => {
      if (finished) return;
      finished = true;
      location.assign(link.href);
    };
    link.classList.add('pressed');
    setTimeout(go, 480);
  });
});
