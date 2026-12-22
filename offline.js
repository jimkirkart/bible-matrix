/* Serves every data/*.json request from the local data/*.js file, so the site needs no server and fetches nothing from the internet.
   The one request it lets out is a reader's own report, sent to the address in report-config.js. */
(function () {
  var D = window.__D = window.__D || {};
  var net = window.fetch ? window.fetch.bind(window) : null;
  function resp(t) { return t == null ? new Response('', { status: 404 }) : new Response(t, { status: 200, headers: { 'Content-Type': 'application/json' } }); }
  window.fetch = function (u) {
    if (net && window.REPORT_FORM && window.REPORT_FORM.action && u === window.REPORT_FORM.action) return net.apply(null, arguments);
    var url = String(u && u.url || u).replace(/^\.\//, '');
    if (/^[a-z][a-z0-9+.-]*:/i.test(url) && url.indexOf(location.origin + '/') !== 0) return Promise.reject(new Error('external requests are disabled'));
    if (!/^data\/.+\.json$/.test(url)) return net ? net.apply(null, arguments) : Promise.reject(new Error('offline'));
    if (D[url] != null) return Promise.resolve(resp(D[url]));
    return new Promise(function (res) {
      var s = document.createElement('script');
      s.src = url.replace(/\.json$/, '.js');
      s.onload = function () { res(resp(D[url])); s.remove(); };
      s.onerror = function () { res(resp(null)); s.remove(); };
      document.head.appendChild(s);
    });
  };
})();
