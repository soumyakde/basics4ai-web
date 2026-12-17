/* Slideshow for the module progression figures (the-curriculum.html).
   Progressive enhancement: without JavaScript every figure is shown in turn.
   No autoplay; buttons, the module picker and the left/right arrow keys move between slides. */
(function () {
  'use strict';
  var root = document.querySelector('[data-slideshow]');
  if (!root) { return; }
  var slides = Array.prototype.slice.call(root.querySelectorAll('.ss-slide'));
  if (slides.length < 2) { return; }
  var picker = root.querySelector('.ss-picker');
  var prev = root.querySelector('[data-ss-prev]');
  var next = root.querySelector('[data-ss-next]');
  var count = root.querySelector('.ss-count');
  var buttons = [];
  var current = 0;

  slides.forEach(function (slide, i) {
    var b = document.createElement('button');
    b.type = 'button';
    b.textContent = 'Module ' + (i + 1);
    b.setAttribute('aria-label', 'Show Module ' + (i + 1) + ' progression');
    b.addEventListener('click', function () { show(i); });
    picker.appendChild(b);
    buttons.push(b);
  });

  function show(i) {
    if (i < 0 || i >= slides.length) { return; }
    current = i;
    slides.forEach(function (s, j) { s.hidden = (j !== i); });
    buttons.forEach(function (b, j) {
      if (j === i) { b.setAttribute('aria-current', 'true'); } else { b.removeAttribute('aria-current'); }
    });
    prev.disabled = (i === 0);
    next.disabled = (i === slides.length - 1);
    count.textContent = 'Module ' + (i + 1) + ' of ' + slides.length;
  }

  prev.addEventListener('click', function () { show(current - 1); });
  next.addEventListener('click', function () { show(current + 1); });
  function onKey(e) {
    if (e.key === 'ArrowLeft') { show(current - 1); e.preventDefault(); }
    if (e.key === 'ArrowRight') { show(current + 1); e.preventDefault(); }
  }
  picker.addEventListener('keydown', onKey);
  root.querySelector('.ss-controls').addEventListener('keydown', onKey);

  root.classList.add('js');
  show(0);
})();
