/* svg-check.js - paste into a served page (javascript_tool) to scan its inline SVG figures.
   Flags: text outside the viewBox, text overlapping other text, text straddling a rect edge
   (partly inside a box). Returns an array of defect strings; [] means clean. */
(function () {
  var out = [];
  function inter(a, b, pad) { return a.x < b.x + b.width - pad && b.x < a.x + a.width - pad && a.y < b.y + b.height - pad && b.y < a.y + a.height - pad; }
  document.querySelectorAll("figure svg").forEach(function (svg, si) {
    var vb = svg.viewBox.baseVal;
    var texts = Array.prototype.slice.call(svg.querySelectorAll("text")).map(function (t) { return { el: t, b: t.getBBox(), s: t.textContent.trim().slice(0, 30) }; });
    texts.forEach(function (t) {
      if (t.b.x < vb.x - 1 || t.b.y < vb.y - 1 || t.b.x + t.b.width > vb.x + vb.width + 1 || t.b.y + t.b.height > vb.y + vb.height + 1) out.push("svg " + si + " out of viewBox: " + t.s);
    });
    for (var i = 0; i < texts.length; i++) for (var j = i + 1; j < texts.length; j++) if (inter(texts[i].b, texts[j].b, 1.5)) out.push("svg " + si + " text overlap: '" + texts[i].s + "' x '" + texts[j].s + "'");
    svg.querySelectorAll("rect").forEach(function (r) {
      if (r.closest("pattern") || r.closest("title")) return;
      var rb = r.getBBox(); if (rb.width > vb.width * 0.95) return;
      texts.forEach(function (t) {
        var b = t.b, inside = b.x >= rb.x - 1 && b.x + b.width <= rb.x + rb.width + 1 && b.y >= rb.y - 1 && b.y + b.height <= rb.y + rb.height + 1;
        if (!inside && inter(b, rb, 2)) out.push("svg " + si + " text crosses box edge: '" + t.s + "' rect@" + Math.round(rb.x) + "," + Math.round(rb.y));
      });
    });
  });
  return out;
})();
