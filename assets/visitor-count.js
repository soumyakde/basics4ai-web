// Counts each browser once. Sends no personal data; the browser only remembers that it was counted.
// Add ?nocount=1 to the home page address once in your own browsers so they are never counted.
(function () {
  var KEY = 'b4ai_counted';
  try {
    if (navigator.doNotTrack === '1') { return; }
    var q = new URLSearchParams(window.location.search);
    if (q.has('nocount')) { localStorage.setItem(KEY, 'owner'); return; }
    if (localStorage.getItem(KEY)) { return; }
    fetch('count.php', { method: 'POST', keepalive: true })
      .then(function (r) { return r.ok ? r.json() : null; })
      .then(function (d) { if (d && d.ok) { localStorage.setItem(KEY, '1'); } })
      .catch(function () {});
  } catch (e) { /* counting is optional: never break the page */ }
})();
