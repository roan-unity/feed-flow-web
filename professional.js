/* Professional collaborations page: the field tabs and the split example. Without this script every panel shows. */
(function () {
  var list = document.querySelector('.pc-tabs');
  if (list) {
    var tabs = [].slice.call(list.querySelectorAll('[role="tab"]'));
    var select = function (tab, focus) {
      tabs.forEach(function (t) {
        var on = t === tab;
        t.setAttribute('aria-selected', String(on));
        t.tabIndex = on ? 0 : -1;
        document.getElementById(t.getAttribute('aria-controls')).hidden = !on;
      });
      if (focus) tab.focus();
    };
    tabs.forEach(function (t, i) {
      var panel = document.getElementById(t.getAttribute('aria-controls'));
      panel.setAttribute('role', 'tabpanel');
      panel.setAttribute('aria-labelledby', t.id);
      t.addEventListener('click', function () { select(t); });
      t.addEventListener('keydown', function (e) {
        var step = e.key === 'ArrowRight' ? 1 : e.key === 'ArrowLeft' ? -1 : 0;
        if (!step) return;
        e.preventDefault();
        select(tabs[(i + step + tabs.length) % tabs.length], true);
      });
    });
    list.hidden = false;
    select(tabs[0]);
  }

  // One Lifetime purchase at the US price. Net is the price after the discount, less Apple's 15%.
  var PRICE = 49.99, APPLE = 0.15, OFF = { 50: 0.2, 40: 0.3 };
  var show = function (share) {
    var pays = Math.round(PRICE * (1 - OFF[share]) * 100) / 100;
    var net = pays * (1 - APPLE);
    var you = net * share / 100;
    document.querySelector('[data-pays]').textContent = '$' + pays.toFixed(2);
    document.querySelector('[data-you]').textContent = '$' + (Math.round(you * 10) / 10).toFixed(2);
    document.querySelector('.pc-bar .pc-you').style.flexGrow = you;
    document.querySelector('.pc-bar .pc-us').style.flexGrow = net - you;
    document.querySelector('.pc-bar .pc-apple').style.flexGrow = pays - net;
  };
  var radios = document.querySelectorAll('input[name="split"]');
  [].forEach.call(radios, function (r) {
    r.addEventListener('change', function () { show(Number(r.value)); });
    if (r.checked) show(Number(r.value));
  });
})();
