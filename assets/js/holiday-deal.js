/* Christmas / New Year 2026 deal on the home page (see assets/css/holiday-deal.css).
   Shows the right theme only while that deal is live in the apps (RevenueCat schedule):
   Christmas 17 Dec 11:00 UTC to 27 Dec 11:00 UTC, New Year 27 Dec 11:00 UTC to 4 Jan 11:00 UTC.
   Preview any time with ?deal=christmas or ?deal=new-year. Remove after 4 Jan 2027. */
(function () {
  var DEALS = [
    { id: 'christmas', start: Date.parse('2026-12-17T11:00:00Z'), end: Date.parse('2026-12-27T11:00:00Z') },
    { id: 'new-year', start: Date.parse('2026-12-27T11:00:00Z'), end: Date.parse('2027-01-04T11:00:00Z') }
  ];

  var preview = (location.search.match(/[?&]deal=(christmas|new-year)\b/) || [])[1];
  var now = Date.now();
  var deal = null;
  for (var i = 0; i < DEALS.length; i++) {
    if (preview ? DEALS[i].id === preview : now >= DEALS[i].start && now < DEALS[i].end) deal = DEALS[i];
  }
  if (!deal) return;

  var root = document.documentElement;
  root.classList.add('deal-' + deal.id);

  function ready(fn) {
    if (document.readyState !== 'loading') fn();
    else document.addEventListener('DOMContentLoaded', fn);
  }

  ready(function () {
    // The end time in the visitor's own time zone ("Sunday, December 27, 12:00").
    var lang = root.lang || 'en';
    var endText = '';
    try {
      endText = new Intl.DateTimeFormat(lang, {
        weekday: 'long', month: 'long', day: 'numeric', hour: 'numeric', minute: '2-digit'
      }).format(new Date(deal.end));
    } catch (e) {}
    document.querySelectorAll('[data-holiday-ends]').forEach(function (el) {
      if (endText) el.textContent = endText;
    });

    // Falling snow (Christmas) or twinkling gold sparkles (New Year) behind the top of the page.
    var sky = document.querySelector('.holiday-sky');
    if (sky && !sky.childElementCount) {
      var reduce = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
      var count = window.innerWidth < 720 ? 14 : 26;
      for (var n = 0; n < count; n++) {
        var s = document.createElement('span');
        var size = 8 + Math.random() * 12;
        s.style.left = (Math.random() * 100).toFixed(2) + '%';
        s.style.fontSize = size.toFixed(1) + 'px';
        if (deal.id === 'christmas') {
          s.className = 'holiday-flake';
          s.textContent = '❄';
          s.style.setProperty('--drift', (Math.random() * 60 - 30).toFixed(0) + 'px');
          s.style.animationDuration = (9 + Math.random() * 9).toFixed(1) + 's';
          s.style.animationDelay = (-Math.random() * 18).toFixed(1) + 's';
          if (reduce) { s.style.top = (Math.random() * 90).toFixed(0) + '%'; s.style.opacity = '0.8'; }
        } else {
          s.className = 'holiday-spark';
          s.textContent = '✦';
          s.style.top = (Math.random() * 92).toFixed(1) + '%';
          s.style.animationDuration = (2.2 + Math.random() * 2.6).toFixed(1) + 's';
          s.style.animationDelay = (-Math.random() * 4).toFixed(1) + 's';
        }
        s.setAttribute('aria-hidden', 'true');
        sky.appendChild(s);
      }
    }

    // The badge opens the deal card.
    var dialog = document.querySelector('.holiday-dialog');
    var opener = document.querySelector('[data-holiday-open]');
    if (!dialog || !opener || typeof dialog.showModal !== 'function') return;
    opener.addEventListener('click', function () {
      dialog.showModal();
      if (typeof window.gtag === 'function') window.gtag('event', 'deal_card_open', { deal: deal.id });
    });
    dialog.querySelectorAll('[data-holiday-close]').forEach(function (b) {
      b.addEventListener('click', function () { dialog.close(); });
    });
    dialog.addEventListener('click', function (event) {
      if (event.target === dialog) dialog.close(); // a tap on the dimmed backdrop
    });
  });
})();
