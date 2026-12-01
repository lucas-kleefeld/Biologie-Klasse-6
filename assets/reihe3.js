/* Modelle der Reihe 3: Nahrung und Verdauung. Ohne Datenspeicherung. */
(function () {
  "use strict";

  function $(id) { return document.getElementById(id); }
  function mischen(a) { a = a.slice(); for (var i = a.length - 1; i > 0; i--) { var j = Math.floor(Math.random() * (i + 1)), t = a[i]; a[i] = a[j]; a[j] = t; } return a; }
  function wahl(gruppe, attr, aufWahl) {
    var knoepfe = gruppe.querySelectorAll("button[" + attr + "]");
    knoepfe.forEach(function (b) {
      b.addEventListener("click", function () {
        knoepfe.forEach(function (k) { k.setAttribute("aria-pressed", k === b ? "true" : "false"); });
        aufWahl(b.getAttribute(attr));
      });
    });
  }

  /* ---------------------------------------------------------- Weg der Nahrung */
  function verdauungsModell() {
    var box = $("vd"); if (!box) return;
    var D = JSON.parse($("vd-daten").textContent);
    var info = {};
    document.querySelectorAll(".vd-liste li[data-teil]").forEach(function (li) {
      info[li.getAttribute("data-teil")] = { name: li.querySelector("strong").textContent, text: li.textContent.replace(/^[^:]*:\s*/, "") };
    });
    var teile = box.querySelectorAll(".vd-teil"), titel = $("vd-titel"), erkl = $("vd-erkl"), stand = $("vd-stand");
    var tabelle = $("vd-naehr"), knoepfe = $("vd-knoepfe"), bissen = $("vd-bissen");
    var modus = "erkunden", reihe = [], pos = 0, fehler = 0, schritt = 0;

    function leeren() { teile.forEach(function (t) { t.classList.remove("aktiv", "richtig", "falsch"); }); }
    function teil(k) { return box.querySelector('.vd-teil[data-teil="' + k + '"]'); }

    function reiseZeigen() {
      var s = D.reise[schritt]; leeren(); teil(s.teil).classList.add("aktiv");
      titel.textContent = (schritt + 1) + ". " + s.titel; erkl.textContent = s.text;
      tabelle.querySelectorAll("tbody td").forEach(function (td, i) {
        td.textContent = s.n[i];
        td.className = /ins Blut|aufgenommen/.test(s.n[i]) ? "vd-fertig" : (/angedaut/.test(s.n[i]) ? "vd-teilweise" : "");
      });
      var p = D.punkte[s.teil];
      bissen.style.display = ""; bissen.setAttribute("cx", p[0]); bissen.setAttribute("cy", p[1]);
      $("vd-zurueck").disabled = schritt === 0;
      $("vd-weiter").textContent = schritt === D.reise.length - 1 ? "Von vorn" : "Weiter";
      stand.textContent = "Station " + (schritt + 1) + " von " + D.reise.length;
    }
    function frage() {
      if (pos >= reihe.length) {
        titel.textContent = "Geschafft!";
        erkl.textContent = "Du hast alle " + reihe.length + " Organe gefunden" + (fehler ? " und dich dabei " + fehler + "-mal vertippt." : ", ohne einen einzigen Fehler. Stark!");
        stand.textContent = "Klicke noch einmal auf „Suchspiel“, um neu zu starten.";
        return;
      }
      titel.textContent = "Finde: " + info[reihe[pos]].name;
      erkl.textContent = "Tippe im Bild auf das passende Organ.";
      stand.textContent = "Organ " + (pos + 1) + " von " + reihe.length + " · Fehler: " + fehler;
    }
    function start(m) {
      modus = m; leeren();
      tabelle.hidden = m !== "reise"; knoepfe.hidden = m !== "reise"; bissen.style.display = "none";
      if (m === "suchen") { reihe = mischen(Object.keys(info)); pos = 0; fehler = 0; frage(); }
      else if (m === "reise") { schritt = 0; reiseZeigen(); }
      else { titel.textContent = "Tippe auf ein Organ"; erkl.textContent = "Dann siehst du hier seinen Namen und seine Aufgabe."; stand.textContent = ""; }
    }
    function waehle(t) {
      var k = t.getAttribute("data-teil");
      if (modus === "erkunden" || modus === "reise") {
        if (modus === "reise") start("erkunden"), box.querySelectorAll("[data-modus]").forEach(function (b) { b.setAttribute("aria-pressed", b.getAttribute("data-modus") === "erkunden" ? "true" : "false"); });
        leeren(); t.classList.add("aktiv"); titel.textContent = info[k].name; erkl.textContent = info[k].text; return;
      }
      if (pos >= reihe.length) return;
      if (k === reihe[pos]) { t.classList.remove("falsch"); t.classList.add("richtig"); pos++; frage(); }
      else if (!t.classList.contains("richtig")) {
        fehler++; t.classList.add("falsch");
        stand.textContent = "Das war: " + info[k].name + ". Versuch es noch einmal. · Fehler: " + fehler;
        setTimeout(function () { t.classList.remove("falsch"); }, 900);
      }
    }
    teile.forEach(function (t) {
      t.addEventListener("click", function () { waehle(t); });
      t.addEventListener("keydown", function (e) { if (e.key === "Enter" || e.key === " ") { e.preventDefault(); waehle(t); } });
    });
    $("vd-weiter").addEventListener("click", function () { schritt = schritt === D.reise.length - 1 ? 0 : schritt + 1; reiseZeigen(); });
    $("vd-zurueck").addEventListener("click", function () { if (schritt > 0) { schritt--; reiseZeigen(); } });
    wahl(box.querySelector(".wahl"), "data-modus", start);
    start("erkunden");
  }

  /* ---------------------------------------------------------- Nährstofflabor */
  var FARBE_LM = { kartoffel: "f-sand", nudeln: "f-gelb-weich", traubensaft: "f-rosa-tief", apfel: "f-gelb-weich", butter: "f-gelb", walnuss: "f-sand", eiklar: "f-weiss", milch: "f-weiss", wasser: "f-blau-weich" };
  var FLUESSIG = { traubensaft: 1, milch: 1, wasser: 1, eiklar: 1 };

  function laborBild(lm, test, nachher, pos) {
    var f = FARBE_LM[lm], s = "";
    function glas(x, fuell) {
      return '<path class="' + fuell + '" d="M' + (x - 30) + ' 110 H ' + (x + 30) + ' L ' + (x + 25) + ' 180 H ' + (x - 25) + ' Z"/>' +
        '<path class="s" fill="none" d="M' + (x - 34) + ' 70 L ' + (x - 25) + ' 180 H ' + (x + 25) + ' L ' + (x + 34) + ' 70"/>';
    }
    function streifen(x, y, feld) {
      return '<rect class="s f-weiss" x="' + (x - 9) + '" y="' + y + '" width="18" height="110" rx="3"/><rect class="s2 ' + feld + '" x="' + (x - 9) + '" y="' + (y + 88) + '" width="18" height="18"/>';
    }
    if (test === "staerke") {
      s += '<ellipse class="s f-blau-weich" cx="200" cy="150" rx="130" ry="34"/>';
      s += FLUESSIG[lm] ? '<ellipse class="' + f + '" cx="200" cy="148" rx="80" ry="18"/>' : '<path class="s ' + f + '" d="M130 150 C 130 120, 270 120, 270 150 C 270 168, 130 168, 130 150 Z"/>';
      s += '<g transform="translate(330 20) rotate(25)"><path class="s f-rosa" d="M-8 0 C -8 -12, 8 -12, 8 0 V 16 H -8 Z"/><path class="s f-weiss" d="M-5 16 H 5 V 60 L 0 74 L -5 60 Z"/></g>';
      if (nachher) s += '<path class="' + (pos ? "lb-blauschwarz" : "lb-braun") + '" d="M180 146 C 186 132, 222 132, 226 146 C 222 160, 186 160, 180 146 Z"/>';
      else s += '<circle class="lb-braun" cx="300" cy="104" r="6"/>';
    } else if (test === "zucker" || test === "eiweiss") {
      s += glas(170, f);
      var feld = nachher ? (pos ? (test === "zucker" ? "lb-gruen" : "lb-blau") : "f-gelb") : "f-gelb";
      s += nachher ? streifen(330, 50, feld) : streifen(170, 40, "f-gelb");
      if (nachher) s += '<text class="hk" x="330" y="190" text-anchor="middle">nach 1 Minute</text>';
    } else {
      s += '<rect class="s f-weiss" x="120" y="30" width="240" height="150" rx="4"/>';
      if (!nachher) s += '<path class="' + f + '" style="opacity:.8" d="M200 100 C 196 80, 246 74, 262 96 C 276 116, 252 132, 226 130 C 204 128, 202 116, 200 100 Z"/><text class="hk" x="240" y="168" text-anchor="middle">frisch aufgerieben</text>';
      else {
        if (pos) s += '<path class="lb-fleck" d="M200 100 C 196 80, 246 74, 262 96 C 276 116, 252 132, 226 130 C 204 128, 202 116, 200 100 Z"/>';
        s += '<text class="hk" x="240" y="168" text-anchor="middle">nach dem Trocknen, gegen das Licht gehalten</text>';
      }
    }
    return s;
  }

  function laborModell() {
    var box = $("lb"); if (!box) return;
    var D = JSON.parse($("lb-daten").textContent), lm = Object.keys(D.lm)[0], test = D.tests[0];
    var bild = $("lb-bild"), txt = $("lb-text"), knopf = $("lb-los"), ausw = $("lb-auswertung");
    var NAME = { staerke: "Stärke", zucker: "Traubenzucker", fett: "Fett", eiweiss: "Eiweiß" };
    var gruppen = box.querySelectorAll(".wahl");
    function vorschau() { bild.innerHTML = laborBild(lm, test, false, false); txt.textContent = D.lm[lm].name + " und Nachweis auf " + NAME[test] + ". Klicke auf „Versuch durchführen“."; }
    wahl(gruppen[0], "data-lm", function (v) { lm = v; vorschau(); });
    wahl(gruppen[1], "data-test", function (v) { test = v; vorschau(); });
    knopf.addEventListener("click", function () {
      var pos = D.lm[lm].erg[D.tests.indexOf(test)] === 1, l = lm, t = test;
      knopf.disabled = true; txt.textContent = "Der Versuch läuft …";
      bild.innerHTML = laborBild(l, t, false, pos);
      setTimeout(function () {
        bild.innerHTML = laborBild(l, t, true, pos);
        var bes = { staerke: pos ? "Die Lösung färbt sich blau-schwarz." : "Die Lösung bleibt braun.",
                    zucker: pos ? "Das Testfeld hat seine Farbe geändert." : "Das Testfeld bleibt gelb.",
                    eiweiss: pos ? "Das Testfeld hat seine Farbe geändert." : "Das Testfeld bleibt gelb.",
                    fett: pos ? "Ein durchscheinender Fleck bleibt." : "Nach dem Trocknen ist kein Fleck mehr zu sehen." }[t];
        txt.textContent = bes + " Ergebnis: " + NAME[t] + (pos ? " ist nachgewiesen (+)." : " ist nicht nachgewiesen (−).");
        var zelle = box.querySelector('td[data-lm="' + l + '"][data-test="' + t + '"]');
        zelle.textContent = pos ? "+" : "−"; zelle.className = pos ? "lb-plus" : "lb-minus";
        knopf.disabled = false;
        var leer = box.querySelectorAll("#lb-tabelle td:empty").length;
        ausw.disabled = leer > 0;
        ausw.textContent = leer > 0 ? "Auswertung ansehen (noch " + leer + " Versuche)" : "Auswertung ansehen";
      }, 900);
    });
    ausw.addEventListener("click", function () {
      var e = $("lb-ergebnis"), h = "<h3>Auswertung</h3><ul>";
      Object.keys(D.lm).forEach(function (k) {
        var gef = D.tests.filter(function (t, i) { return D.lm[k].erg[i] === 1; }).map(function (t) { return NAME[t]; });
        h += "<li><strong>" + D.lm[k].name + ":</strong> " + (gef.length ? gef.join(", ") : (k === "wasser" ? "nichts nachgewiesen. So sieht ein negatives Ergebnis aus." : "nichts nachgewiesen")) + "</li>";
      });
      e.innerHTML = h + "</ul><p>Milch enthält auch Zucker, aber Milchzucker. Der Teststreifen reagiert nur auf Traubenzucker.</p>";
      e.hidden = false;
    });
    vorschau();
    ausw.textContent = "Auswertung ansehen (noch " + box.querySelectorAll("#lb-tabelle td").length + " Versuche)";
  }

  /* ---------------------------------------------------------- Oberflächenvergrößerung */
  var STUFEN = [
    { f: 1, titel: "Glatter Schlauch", text: "Wäre der Dünndarm innen glatt, stünde nur diese kleine Fläche für die Aufnahme der Nährstoffe zur Verfügung. Ein Kästchen steht für diese Fläche." },
    { f: 3, titel: "Mit Falten: etwa 3-mal so viel Fläche", text: "Die Darmwand liegt in vielen Falten. Auf derselben Länge ist die Fläche jetzt etwa dreimal so groß." },
    { f: 30, titel: "Mit Darmzotten: etwa 30-mal so viel Fläche", text: "Auf den Falten sitzen Millionen fingerförmiger Darmzotten mit Blutgefäßen. Sie vergrößern die Fläche noch einmal etwa um das Zehnfache." },
    { f: 600, titel: "Mit Mikrozotten: etwa 600-mal so viel Fläche", text: "Jede Zelle auf den Zotten trägt winzige Mikrozotten. Insgesamt ist die Fläche jetzt etwa 600-mal so groß wie bei einem glatten Schlauch. So können sehr viele Nährstoffbausteine gleichzeitig ins Blut gelangen." }
  ];
  function wand(stufe) {
    var s = '<rect class="f-rosa-weich" x="0" y="0" width="300" height="200"/>', y = 150, d;
    if (stufe === 0) d = "M0 " + y + " H 300";
    else {
      d = "M0 " + y;
      for (var k = 0; k < 5; k++) d += " C " + (k * 60 + 15) + " 70, " + (k * 60 + 45) + " 70, " + (k * 60 + 60) + " " + y;
    }
    s += '<path class="f-rosa" d="' + d + ' V 200 H 0 Z"/><path class="s" fill="none" d="' + d + '"/>';
    if (stufe >= 2) {
      for (var k2 = 0; k2 < 5; k2++) {
        var cx = k2 * 60 + 30;
        [-14, 0, 14].forEach(function (dx, i) {
          var x = cx + dx, basis = 150 - 60 * (1 - Math.pow(dx / 30, 2)) + 6, top = basis - 44;
          s += '<path class="s2 f-rosa" d="M' + (x - 5) + ' ' + basis + ' V ' + (top + 6) + ' A 5 5 0 0 1 ' + (x + 5) + ' ' + (top + 6) + ' V ' + basis + '"/>';
          if (stufe >= 3) s += '<path class="s2" fill="none" d="M' + (x - 4) + ' ' + (top + 1) + ' l -1 -4 M ' + x + ' ' + top + ' v -4 M ' + (x + 4) + ' ' + (top + 1) + ' l 1 -4"/>';
        });
      }
    }
    s += '<text class="hk" x="150" y="190" text-anchor="middle">Darmwand im Querschnitt</text>';
    return s;
  }
  function raster(n) {
    var s = "", spalten = 30, groesse = 9;
    for (var i = 0; i < 600; i++) {
      var x = 7 + (i % spalten) * groesse, y = 6 + Math.floor(i / spalten) * groesse;
      s += '<rect x="' + x + '" y="' + y + '" width="' + (groesse - 2) + '" height="' + (groesse - 2) + '" rx="1.5" class="' + (i < n ? "zo-an" : "zo-aus") + '"/>';
    }
    return s;
  }
  function zottenModell() {
    var box = $("zo"); if (!box) return;
    function zeige(stufe) {
      stufe = +stufe;
      $("zo-wand").innerHTML = wand(stufe);
      $("zo-raster").innerHTML = raster(STUFEN[stufe].f);
      $("zo-raster").setAttribute("aria-label", STUFEN[stufe].f + " von 600 Kästchen sind gefärbt");
      $("zo-titel").textContent = STUFEN[stufe].titel; $("zo-text").textContent = STUFEN[stufe].text;
    }
    wahl(box.querySelector(".wahl"), "data-stufe", zeige);
    zeige(0);
  }

  function init() { verdauungsModell(); laborModell(); zottenModell(); }
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", init); else init();
})();
