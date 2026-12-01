"""Zeichnungen der Reihe 3: Nahrung und Verdauung."""
import math
import zeichnungen as Z
from zeichnungen import svg, deko, text, pfeil, linie, blob, funkeln, tropfen, apfel, herz


def _g(x, y, s, inhalt, drehung=0):
    return f'<g transform="translate({x} {y}) rotate({drehung}) scale({s})">{inhalt}</g>'


# ---------------------------------------------------------------- Lebensmittel
def brot(x, y, s=1.0):
    return _g(x, y, s, '<path class="s f-sand" d="M-30 18 V -6 C -40 -10, -38 -30, -18 -30 H 18 C 38 -30, 40 -10, 30 -6 V 18 Z"/>'
                       '<path class="s2 f-gelb-weich" d="M-22 12 V -4 C -30 -8, -28 -22, -14 -22 H 14 C 28 -22, 30 -8, 22 -4 V 12 Z"/>'
                       '<circle class="s2" fill="none" cx="-8" cy="-8" r="2"/><circle class="s2" fill="none" cx="8" cy="2" r="2"/><circle class="s2" fill="none" cx="4" cy="-14" r="1.6"/>')


def kartoffel(x, y, s=1.0):
    return _g(x, y, s, '<path class="s f-sand" d="M-30 4 C -32 -16, -8 -24, 10 -20 C 30 -16, 36 0, 28 12 C 18 26, -26 24, -30 4 Z"/>'
                       '<circle class="d" cx="-12" cy="-6" r="1.6"/><circle class="d" cx="10" cy="-8" r="1.6"/><circle class="d" cx="4" cy="8" r="1.6"/><circle class="d" cx="20" cy="4" r="1.4"/>')


def nudeln(x, y, s=1.0):
    i = '<path class="s f-weiss" d="M-34 0 H 34 C 34 22, -34 22, -34 0 Z"/>'
    for k in range(6):
        i += f'<path class="s2 f-gelb" d="M{-24 + k * 9} -2 c 4 -10, 10 -14, 14 -8 c -2 6, -10 10, -14 8 Z"/>'
    return _g(x, y, s, i)


def butter(x, y, s=1.0):
    return _g(x, y, s, '<path class="s f-gelb" d="M-30 -4 L -10 -18 H 30 L 10 -4 Z"/><path class="s f-gelb" d="M-30 -4 H 10 V 14 H -30 Z"/><path class="s f-gelb-weich" d="M10 -4 L 30 -18 V 0 L 10 14 Z"/>')


def oel(x, y, s=1.0):
    return _g(x, y, s, '<path class="s f-gelb" d="M-12 30 V -6 C -12 -14, -6 -16, -6 -22 V -32 H 6 V -22 C 6 -16, 12 -14, 12 -6 V 30 Z"/>'
                       '<rect class="s f-gruen" x="-8" y="-40" width="16" height="9" rx="2"/><path class="s2 f-weiss" d="M-10 2 H 10 V 18 H -10 Z"/>'
                       + tropfen(0, 10, 0.4, "f-gelb"))


def nuss(x, y, s=1.0):
    return _g(x, y, s, '<path class="s f-sand" d="M0 -22 C 18 -22, 24 -6, 22 6 C 20 20, 8 24, 0 24 C -8 24, -20 20, -22 6 C -24 -6, -18 -22, 0 -22 Z"/>'
                       '<path class="s2" fill="none" d="M0 -22 V 24 M -8 -14 c 6 6, -6 12, 0 18 M 8 -14 c -6 6, 6 12, 0 18 M -14 4 c 4 4, -2 10, 4 12 M 14 4 c -4 4, 2 10, -4 12"/>')


def ei(x, y, s=1.0, aufgeschlagen=False):
    if aufgeschlagen:
        return _g(x, y, s, '<path class="s f-weiss" d="M-30 4 C -34 -14, -14 -22, 0 -18 C 16 -24, 36 -12, 30 6 C 26 22, -24 24, -30 4 Z"/><circle class="s f-gelb" cx="0" cy="0" r="10"/>')
    return _g(x, y, s, '<path class="s f-sand" d="M0 -26 C 16 -26, 22 2, 20 10 C 18 22, 8 26, 0 26 C -8 26, -18 22, -20 10 C -22 2, -16 -26, 0 -26 Z"/>')


def kaese(x, y, s=1.0):
    return _g(x, y, s, '<path class="s f-gelb" d="M-30 16 V -4 L 24 -22 L 30 -4 V 16 Z"/><path class="s2 f-gelb-weich" d="M-30 -4 L 24 -22 L 30 -4 Z"/>'
                       '<circle class="s2 f-gelb-weich" cx="-14" cy="6" r="4"/><circle class="s2 f-gelb-weich" cx="10" cy="4" r="3"/><circle class="s2 f-gelb-weich" cx="20" cy="10" r="2.5"/>')


def fisch(x, y, s=1.0):
    return _g(x, y, s, '<path class="s f-blau" d="M-30 0 C -16 -18, 14 -18, 22 0 C 14 18, -16 18, -30 0 Z"/><path class="s f-blau" d="M20 0 L 36 -14 V 14 Z"/>'
                       '<circle class="d" cx="-16" cy="-3" r="2"/><path class="s2" fill="none" d="M-6 -10 c 4 6, 4 14, 0 20"/>')


def bohne(x, y, s=1.0):
    return _g(x, y, s, '<path class="s f-rosa" d="M-20 -6 C -20 -18, 0 -20, 4 -10 C 8 -2, 16 -6, 20 2 C 24 14, -2 20, -14 12 C -22 6, -20 0, -20 -6 Z"/>')


def moehre(x, y, s=1.0, drehung=-30):
    return _g(x, y, s, '<path class="s f-sand" style="fill:#f2a65a" d="M-6 -24 C 6 -24, 8 -20, 6 -10 L 0 30 L -6 -10 C -8 -20, -14 -24, -6 -24 Z"/>'
                       '<path class="s2 k-gruen" fill="none" d="M-2 -24 l -8 -14 M 0 -24 l 0 -16 M 2 -24 l 8 -14"/>'
                       '<path class="s2" fill="none" d="M-4 -4 h 6 M -2 8 h 4"/>', drehung)


def glas(x, y, s=1.0, fuellung="f-blau-weich"):
    return _g(x, y, s, f'<path class="{fuellung}" d="M-14 -8 H 14 L 11 26 H -11 Z"/><path class="s" fill="none" d="M-17 -28 L -12 26 H 12 L 17 -28"/><path class="s2" fill="none" d="M-15 -8 H 15"/>')


def milch(x, y, s=1.0):
    return _g(x, y, s, '<path class="s f-weiss" d="M-16 30 V -12 L -8 -26 H 8 L 16 -12 V 30 Z"/><path class="s f-blau-weich" d="M-8 -26 H 8 L 16 -12 H -16 Z"/>'
                       '<path class="s2 f-blau" d="M-10 0 h 20 v 14 h -20 z"/>')


def bonbon(x, y, s=1.0):
    return _g(x, y, s, '<path class="s f-rosa" d="M-24 -10 L -12 0 L -24 10 Z"/><path class="s f-rosa" d="M24 -10 L 12 0 L 24 10 Z"/><circle class="s f-rosa-tief" cx="0" cy="0" r="13"/>'
                       '<path class="s2" fill="none" d="M-6 -8 l 12 16 M 2 -12 l 8 10"/>')


def chips(x, y, s=1.0):
    return _g(x, y, s, '<path class="s f-rosa" d="M-20 28 L -24 -24 Q 0 -32 24 -24 L 20 28 Q 0 34 -20 28 Z"/>'
                       '<path class="s f-gelb" d="M-12 -24 C -14 -38, 4 -40, 6 -28"/><path class="s f-gelb" d="M2 -26 C 4 -40, 20 -38, 16 -24"/>'
                       '<rect class="s2 f-weiss" x="-14" y="-4" width="28" height="16" rx="3"/>')


def lupe_klein(x, y, s=1.0):
    return _g(x, y, s, '<circle class="s f-weiss" cx="0" cy="0" r="16"/><path class="s" fill="none" stroke-width="5" d="M11 11 L 26 26"/>')


# ---------------------------------------------------------------- Laborgeräte
def reagenzglas(x, y, s=1.0, fuellung="f-blau-weich", hoehe=40):
    return _g(x, y, s, f'<path class="{fuellung}" d="M-10 {60 - hoehe} V 52 A 10 10 0 0 0 10 52 V {60 - hoehe} Z"/>'
                       '<path class="s" fill="none" d="M-12 -10 H -10 V 52 A 10 10 0 0 0 10 52 V -10 H 12"/>')


def teststreifen(x, y, s=1.0, farbe="f-gelb"):
    return _g(x, y, s, f'<rect class="s f-weiss" x="-6" y="-40" width="12" height="70" rx="2"/><rect class="s2 {farbe}" x="-6" y="18" width="12" height="12"/>')


def pipette(x, y, s=1.0, drehung=0):
    return _g(x, y, s, '<path class="s f-rosa" d="M-7 -40 C -7 -50, 7 -50, 7 -40 V -26 H -7 Z"/><path class="s f-weiss" d="M-4 -26 H 4 V 10 L 0 22 L -4 10 Z"/>', drehung)


# ---------------------------------------------------------------- Abbildungen
def naehrstoffe():
    karten = [
        ("Kohlenhydrate", "f-gelb-weich", "Energie", brot(-48, 0, 0.8) + kartoffel(0, 6, 0.75) + nudeln(48, 4, 0.7)),
        ("Fette", "f-gelb", "viel Energie", butter(-48, 4, 0.75) + oel(2, 0, 0.8) + nuss(50, 4, 0.75)),
        ("Eiweiße", "f-rosa-weich", "Baustoffe", ei(-48, 0, 0.75) + fisch(4, 4, 0.7) + bohne(52, 4, 0.8)),
    ]
    i = ""
    for k, (titel, f, rolle, bild) in enumerate(karten):
        x = 110 + k * 210
        i += f'<rect class="s2 {f}" x="{x - 98}" y="10" width="196" height="170" rx="18"/>' + text(x, 44, titel, "h")
        i += _g(x, 104, 1, bild) + text(x, 166, rolle, "hk")
    zus = [("Vitamine", lambda: apfel(0, 0, 0.7) + moehre(32, -2, 0.55)),
           ("Mineralstoffe", lambda: milch(0, -2, 0.62)),
           ("Ballaststoffe", lambda: brot(0, 0, 0.6) + apfel(36, 2, 0.5)),
           ("Wasser", lambda: glas(0, -2, 0.8))]
    i += f'<rect class="s2 f-blau-weich" x="12" y="196" width="616" height="150" rx="18"/>' + text(320, 226, "Außerdem wichtig, aber ohne Energie:", "hk")
    for k, (n, f) in enumerate(zus):
        x = 92 + k * 152
        i += _g(x, 280, 1, f()) + text(x, 334, n, "h")
    return svg("0 0 640 356", i, "Was in unserer Nahrung steckt",
               "Drei Nährstoffgruppen: Kohlenhydrate in Brot, Kartoffeln und Nudeln liefern Energie. Fette in Butter, Öl und Nüssen liefern besonders viel Energie. Eiweiße in Eiern, Fisch und Bohnen sind Baustoffe. Außerdem braucht der Körper Vitamine, Mineralstoffe, Ballaststoffe und Wasser.")


def nachweise():
    tests = [
        ("Stärke", "Iod-Lösung", "blau-schwarz",
         kartoffel(-22, 30, 0.85).replace('class="s f-sand"', 'class="s f-sand"') + '<path class="d" d="M-30 26 C -26 18, -12 18, -10 28 C -14 36, -28 36, -30 26 Z" opacity=".85"/>' + pipette(10, -10, 0.8, 20)),
        ("Traubenzucker", "Glucose-Teststreifen", "Farbe ändert sich",
         teststreifen(-24, 10, 0.9, "f-gelb") + teststreifen(24, 10, 0.9, "f-gruen") + text(-24, 58, "vorher", "tk") + text(24, 58, "nachher", "tk")),
        ("Fett", "Fettfleckprobe", "Fleck bleibt",
         '<rect class="s f-weiss" x="-38" y="-16" width="76" height="60" rx="4"/><path class="f-gelb-weich" style="stroke:var(--tinte-weich)" stroke-width="1.5" d="M-12 4 C -16 -6, 6 -10, 12 0 C 18 10, 6 22, -4 20 C -14 18, -10 10, -12 4 Z"/>' + butter(18, -24, 0.45)),
        ("Eiweiß", "Eiweiß-Teststreifen", "Farbe ändert sich",
         teststreifen(-24, 10, 0.9, "f-gelb") + teststreifen(24, 10, 0.9, "f-blau") + text(-24, 58, "vorher", "tk") + text(24, 58, "nachher", "tk")),
    ]
    i = ""
    for k, (n, mittel, ergebnis, bild) in enumerate(tests):
        x = 82 + k * 160
        i += f'<rect class="s2 f-weiss" x="{x - 74}" y="8" width="148" height="240" rx="16"/>' + text(x, 40, n, "h")
        i += _g(x, 118, 1, bild) + text(x, 204, mittel, "tk") + text(x, 230, "→ " + ergebnis, "tk")
    return svg("0 0 640 256", i, "Vier Nährstoffnachweise",
               "Stärke: Iod-Kaliumiodid-Lösung färbt sich blau-schwarz. Traubenzucker: Der Glucose-Teststreifen ändert seine Farbe. Fett: Auf Papier bleibt ein durchscheinender Fleck. Eiweiß: Der Eiweiß-Teststreifen ändert seine Farbe.")


PYRAMIDE = [
    # Stufe von unten, Bausteine, Farbe, Name, Beispiele
    (6, "f-gruen", "Getränke", "Wasser, ungesüßter Tee"),
    (5, "f-gruen", "Gemüse und Obst", "3 Gemüse, 2 Obst"),
    (4, "f-gruen", "Getreide und Kartoffeln", "Brot, Nudeln, Reis, am besten Vollkorn"),
    (4, "f-gelb", "Milch, Fleisch, Fisch, Eier", "3 Milchprodukte, 1 Fleisch, Fisch oder Ei"),
    (2, "f-gelb", "Fette und Öle", "Öl, Butter, Nüsse"),
    (1, "f-rosa-tief", "Süßes und Snacks", "Süßigkeiten, Chips, Limo"),
]


def pyramide(beschriften=True):
    b, h = 52, 44
    i = ""
    for stufe, (n, f, name, bsp) in enumerate(PYRAMIDE):
        y = 330 - stufe * h
        x0 = 200 - n * b / 2
        for k in range(n):
            i += f'<rect class="s2 {f}" x="{x0 + k * b + 2:.0f}" y="{y - h + 3}" width="{b - 4}" height="{h - 5}" rx="7"/>'
        if beschriften:
            i += f'<path class="s2 gestrichelt" fill="none" d="M{200 + n * b / 2 + 8:.0f} {y - h / 2:.0f} H 372"/>'
            i += text(380, y - h / 2 + 1, name, "h", "start") + text(380, y - h / 2 + 19, bsp, "hk", "start")
    i += text(16, 356, "Ein Baustein = eine Portion. Eine Portion passt etwa in deine Hand.", "hk", "start")
    for y, t, f in [(330 - 1.5 * h, "reichlich", "k-gruen"), (330 - 4 * h, "mäßig", "k-bernstein"), (330 - 5.5 * h, "sparsam", "k-koralle")]:
        i += text(16, y + 5, t, "hk " + f.replace("k-", "t-"), "start")
    return svg("0 0 720 366" if beschriften else "0 0 400 366", i, "Die Ernährungspyramide",
               "Eine Pyramide aus 22 Bausteinen, ein Baustein ist eine Portion. Unten 6 Bausteine Getränke, darüber 5 Gemüse und Obst, 4 Getreide und Kartoffeln, 4 Milchprodukte sowie Fleisch, Fisch und Eier, 2 Fette und Öle und ganz oben 1 Baustein Süßes und Snacks. Grün heißt reichlich, gelb mäßig, rot sparsam.")


def energiewaage():
    i = ('<path class="s" fill="none" d="M320 60 V 250 M 260 260 H 380 M 320 250 L 300 260 M 320 250 L 340 260"/>'
         '<path class="s" fill="none" d="M150 80 L 490 80"/><circle class="s f-gelb" cx="320" cy="72" r="10"/>'
         '<path class="s2" fill="none" d="M170 80 L 140 150 M 170 80 L 200 150 M 470 80 L 440 150 M 470 80 L 500 150"/>'
         '<path class="s f-sand" d="M110 150 H 230 C 226 176, 114 176, 110 150 Z"/><path class="s f-sand" d="M410 150 H 530 C 526 176, 414 176, 410 150 Z"/>')
    i += brot(146, 130, 0.5) + apfel(176, 132, 0.45) + nudeln(206, 136, 0.42)
    fig = ('<circle class="s f-gruen" cx="0" cy="-30" r="8"/><path class="s" fill="none" stroke-width="5" d="M0 -22 L -4 0 M -4 0 L 8 18 M -4 0 L -18 14 M -2 -16 L 14 -8 M -2 -16 L -16 -20"/>')
    i += _g(470, 136, 1, fig)
    i += text(170, 206, "Energie, die du isst", "h") + text(470, 206, "Energie, die du verbrauchst", "h")
    i += text(170, 230, "aus der Nahrung", "hk") + text(470, 230, "Wachsen, Denken, Bewegung", "hk")
    i += text(320, 30, "Im Gleichgewicht bleibt das Körpergewicht gleich.", "hk")
    return svg("0 0 640 270", i, "Die Energiewaage",
               "Eine Waage mit zwei Schalen: links die Energie aus der Nahrung, rechts die Energie, die der Körper für Wachstum, Denken und Bewegung verbraucht. Sind beide gleich, bleibt das Gewicht gleich.")


# ---------------------------------------------------------------- Verdauungsorgane
VD_TEILE = [
    ("mund", "Mund", "Die Zähne zerkleinern die Nahrung, die Zunge mischt sie mit Speichel. Der Speichel macht die Nahrung gleitfähig und beginnt schon, Stärke zu zerlegen."),
    ("speiseroehre", "Speiseröhre", "Ein etwa 25 cm langer Muskelschlauch. Ihre Muskeln schieben den Speisebrei wellenartig in den Magen, sogar im Handstand."),
    ("magen", "Magen", "Ein dehnbarer Muskelsack. Der Magensaft enthält Salzsäure, die Krankheitserreger abtötet, und Stoffe, die Eiweiße zerlegen. Der Speisebrei bleibt einige Stunden im Magen."),
    ("leber", "Leber", "Das größte innere Organ. Sie bildet die Gallenflüssigkeit, speichert Nährstoffe und baut Giftstoffe ab, zum Beispiel Alkohol."),
    ("galle", "Gallenblase", "Speichert die Gallenflüssigkeit aus der Leber. Die Galle zerteilt Fett im Dünndarm in winzige Tröpfchen."),
    ("bauchspeichel", "Bauchspeicheldrüse", "Bildet Verdauungssaft, der in den Dünndarm fließt. Er zerlegt Kohlenhydrate, Eiweiße und Fette."),
    ("duenndarm", "Dünndarm", "Etwa 3 bis 5 Meter lang. Hier werden die Nährstoffe vollständig in kleine Bausteine zerlegt und durch die Darmwand ins Blut aufgenommen."),
    ("dickdarm", "Dickdarm", "Etwa 1,5 Meter lang. Er entzieht dem Speisebrei Wasser und Mineralstoffe. Viele nützliche Bakterien leben hier."),
    ("enddarm", "Enddarm", "Der letzte Abschnitt des Dickdarms. Hier sammelt sich der Kot."),
    ("after", "After", "Ein Schließmuskel hält den Darm verschlossen. Beim Toilettengang wird der Kot ausgeschieden."),
]


def _vd_teile():
    T = {}
    T["speiseroehre"] = ('<path class="s" fill="none" style="stroke-width:13px" stroke-linecap="round" d="M180 108 C 180 160, 186 210, 204 254"/>'
                         '<path class="kf-s" fill="none" style="stroke:var(--ill-rosa);stroke-width:8px" stroke-linecap="round" d="M180 108 C 180 160, 186 210, 204 254"/>')
    T["bauchspeichel"] = '<path class="s f-sand kf" d="M168 336 C 190 326, 240 322, 266 330 C 270 342, 236 350, 204 350 C 184 350, 166 346, 168 336 Z"/>'
    dick = "M120 470 C 112 440, 110 400, 116 372 C 120 356, 140 356, 180 358 C 220 360, 244 356, 250 366 C 258 390, 256 440, 250 468 C 244 486, 214 486, 186 488"
    T["dickdarm"] = (f'<path class="s" fill="none" style="stroke-width:27px" stroke-linecap="round" d="{dick}"/>'
                     f'<path class="kf-s" fill="none" style="stroke:var(--ill-blau);stroke-width:21px" stroke-linecap="round" d="{dick}"/>'
                     + "".join(f'<path class="s2" fill="none" d="{d}"/>' for d in ["M106 420 h 20", "M106 396 h 20", "M150 348 v 20", "M210 350 v 20", "M244 410 h 20", "M244 440 h 20"]))
    duenn = ("M150 392 C 170 380, 210 380, 228 392 C 236 404, 206 408, 180 404 C 150 400, 140 414, 150 424 C 166 434, 214 426, 228 436 "
             "C 236 450, 200 456, 176 452 C 150 448, 142 458, 152 466 C 164 474, 186 470, 186 486")
    T["duenndarm"] = (f'<path class="s" fill="none" style="stroke-width:15px" stroke-linecap="round" d="{duenn}"/>'
                      f'<path class="kf-s" fill="none" style="stroke:var(--ill-rosa-weich);stroke-width:10px" stroke-linecap="round" d="{duenn}"/>')
    T["leber"] = '<path class="s f-rosa-tief kf" d="M96 252 C 104 222, 196 214, 230 236 C 232 250, 210 262, 186 276 C 160 292, 132 304, 112 300 C 96 296, 92 272, 96 252 Z"/>'
    T["galle"] = '<path class="s f-gruen kf" d="M160 294 C 152 296, 150 312, 158 318 C 166 322, 174 312, 172 300 C 170 292, 164 292, 160 294 Z"/>'
    T["magen"] = ('<path class="s f-rosa kf" d="M200 250 C 234 230, 274 254, 268 292 C 262 326, 220 338, 196 322 C 184 312, 192 298, 206 298 '
                  'C 224 296, 234 280, 224 268 C 216 260, 206 262, 200 250 Z"/><path class="s2" fill="none" d="M226 282 c 10 4, 20 0, 26 -8 M 214 312 c 14 0, 30 -6, 40 -18"/>')
    T["enddarm"] = ('<path class="s" fill="none" style="stroke-width:21px" stroke-linecap="round" d="M186 488 V 522"/>'
                    '<path class="kf-s" fill="none" style="stroke:var(--ill-blau-tief);stroke-width:15px" stroke-linecap="round" d="M186 488 V 522"/>')
    T["after"] = '<circle class="s f-papier kf" cx="186" cy="538" r="8"/><circle class="d" cx="186" cy="538" r="2.5"/>'
    T["mund"] = ('<path class="s f-rosa-tief kf" d="M164 82 C 172 76, 188 76, 196 82 C 188 92, 172 92, 164 82 Z"/>'
                 '<path class="s2" fill="none" d="M164 82 H 196"/>')
    return T


VD_REIHENFOLGE = ["speiseroehre", "bauchspeichel", "dickdarm", "duenndarm", "leber", "galle", "magen", "enddarm", "after", "mund"]
VD_PUNKTE = {"mund": (180, 84), "speiseroehre": (183, 170), "magen": (232, 290), "duenndarm": (190, 420), "dickdarm": (250, 420),
             "enddarm": (186, 506), "after": (186, 538), "leber": (150, 262), "galle": (162, 306), "bauchspeichel": (250, 340)}


def koerper():
    return ('<circle class="s f-papier" cx="180" cy="62" r="44"/>'
            '<circle class="d" cx="164" cy="56" r="3"/><circle class="d" cx="196" cy="56" r="3"/>'
            '<path class="s f-papier" d="M166 104 V 124 C 120 126, 80 136, 70 160 C 62 200, 70 260, 82 300 C 88 360, 84 440, 96 520 C 120 548, 240 548, 264 520 '
            'C 276 440, 272 360, 278 300 C 290 260, 298 200, 290 160 C 280 136, 240 126, 194 124 V 104"/>'
            '<path class="s2" fill="none" d="M120 230 C 150 214, 210 214, 240 230"/>')


def verdauungsorgane(beschriften=True, interaktiv=False, dx=80):
    T = _vd_teile()
    teile = ""
    for k in VD_REIHENFOLGE:
        if interaktiv:
            name = dict((a, b) for a, b, _ in VD_TEILE)[k]
            teile += f'<g class="vd-teil" data-teil="{k}" tabindex="0" role="button" aria-label="{name}">{T[k]}</g>'
        else:
            teile += T[k]
    i = f'<g transform="translate({dx} 0)">' + koerper() + teile
    if interaktiv:
        i += '<circle id="vd-bissen" class="s f-gelb" r="9" cx="180" cy="84" style="display:none"/>'
    i += '</g>'
    if beschriften:
        L = [  # (Teil, Punkt am Organ, Textposition, Seite)
            ("Mund", (164, 84), 40, "l"), ("Speiseröhre", (184, 170), 150, "r"), ("Leber", (110, 262), 250, "l"),
            ("Gallenblase", (156, 308), 320, "l"), ("Magen", (262, 280), 262, "r"), ("Bauchspeicheldrüse", (262, 336), 334, "r"),
            ("Dickdarm", (110, 420), 420, "l"), ("Dünndarm", (222, 436), 416, "r"), ("Enddarm", (194, 506), 484, "r"), ("After", (180, 538), 540, "l")]
        for name, (px, py), ty, seite in L:
            px += dx
            if seite == "l":
                i += linie(px, py, 112, ty, "s2 gestrichelt") + text(104, ty + 5, name, "h", "end")
            else:
                i += linie(px, py, 408, ty, "s2 gestrichelt") + text(416, ty + 5, name, "h", "start")
        vb = "0 0 560 560"
    else:
        vb = "40 0 440 560"
    beschr = "Umriss eines Menschen mit den Verdauungsorganen: Mund, Speiseröhre, Magen, Leber mit Gallenblase, Bauchspeicheldrüse, Dünndarm, Dickdarm, Enddarm und After."
    if interaktiv:
        return f'<svg class="ill vd-bild" id="vd-bild" viewBox="{vb}" role="group" aria-label="Verdauungsorgane zum Antippen" xmlns="http://www.w3.org/2000/svg">{i}</svg>'
    return svg(vb, i, "Die Verdauungsorgane des Menschen", beschr)


def zerlegung():
    def kette(x, y, n, f, form="kreis", verbunden=True):
        s = ""
        if verbunden:
            s += f'<path class="s2" fill="none" d="M{x} {y} H {x + (n - 1) * 18}"/>'
        for k in range(n):
            cx = x + k * 18
            if form == "kreis":
                s += f'<circle class="s2 {f}" cx="{cx}" cy="{y}" r="7"/>'
            elif form == "quadrat":
                s += f'<rect class="s2 {f}" x="{cx - 7}" y="{y - 7}" width="14" height="14" rx="2"/>'
            else:
                s += f'<path class="s2 {f}" d="M{cx} {y - 8} L {cx + 8} {y + 6} H {cx - 8} Z"/>'
        return s

    def einzeln(x, y, n, f, form):
        s = ""
        for k in range(n):
            s += kette(x + (k % 3) * 22, y + (k // 3) * 22 - 10, 1, f, form, False)
        return s

    schere = ('<circle class="s2 f-weiss" cx="-6" cy="8" r="6"/><circle class="s2 f-weiss" cx="6" cy="8" r="6"/>'
              '<path class="s" fill="none" d="M-3 3 L 8 -16 M 3 3 L -8 -16"/>')
    reihen = [("Stärke (Kohlenhydrat)", "Traubenzucker", "f-gelb", "kreis", 9),
              ("Eiweiß", "Eiweißbausteine", "f-rosa", "quadrat", 8),
              ("Fett", "Fettbausteine", "f-sand", "dreieck", 6)]
    i = text(130, 26, "großer Nährstoff", "hk") + text(510, 26, "kleine Bausteine", "hk")
    for r, (a, b, f, form, n) in enumerate(reihen):
        y = 70 + r * 80
        i += kette(40, y, n, f, form) + text(40, y + 30, a, "hk", "start")
        i += pfeil(250, y, 410, y, "s") + _g(330, y - 18, 1, schere) + text(330, y + 26, "Verdauungssäfte", "hk")
        i += einzeln(460, y, 6, f, form) + text(482, y + 34, b, "hk")
    return svg("0 0 640 300", i, "Nährstoffe werden in kleine Bausteine zerlegt",
               "Drei Reihen: Eine lange Kette aus Stärke wird von Verdauungssäften in einzelne Traubenzucker-Bausteine zerlegt. Eiweiß wird in Eiweißbausteine zerlegt, Fett in Fettbausteine. Nur die kleinen Bausteine können ins Blut gelangen.")


def zotte():
    i = ""
    # 1: Dünndarm-Stück mit Falten
    i += '<defs><clipPath id="zo-k1"><circle cx="110" cy="150" r="94"/></clipPath></defs>'
    i += '<circle class="s f-rosa-weich" cx="110" cy="150" r="96"/>'
    welle = "M10 170 " + " ".join(f"C {10 + k * 40 + 10} 90, {10 + k * 40 + 30} 90, {10 + k * 40 + 40} 170" for k in range(6)) + " V 260 H 10 Z"
    i += f'<path class="s f-rosa" clip-path="url(#zo-k1)" d="{welle}"/>'
    i += text(110, 274, "Falten in der Darmwand", "hk")
    # 2: Zotten
    i += '<circle class="s f-rosa-weich" cx="330" cy="150" r="96"/>'
    for k in range(5):
        x = 262 + k * 34
        i += f'<path class="s f-rosa" d="M{x - 12} 232 V 120 C {x - 12} 100, {x + 12} 100, {x + 12} 120 V 232 Z"/>'
        i += f'<path class="s2 k-rosa" fill="none" d="M{x - 4} 230 V 124 C {x - 4} 114, {x + 4} 114, {x + 4} 124 V 230"/>'
    i += text(330, 274, "Darmzotten mit Blutgefäßen", "hk")
    # 3: Zelle mit Mikrozotten
    i += '<circle class="s f-rosa-weich" cx="550" cy="150" r="96"/>'
    i += '<rect class="s f-rosa" x="490" y="120" width="120" height="96" rx="6"/>'
    for k in range(14):
        x = 496 + k * 8.2
        i += f'<rect class="s2 f-rosa" x="{x:.1f}" y="98" width="5" height="24" rx="2.5"/>'
    i += '<circle class="s2 f-papier" cx="550" cy="172" r="14"/>'
    i += text(550, 274, "Mikrozotten auf jeder Zelle", "hk")
    i += pfeil(206, 140, 236, 140, "s") + pfeil(426, 140, 456, 140, "s")
    i += text(330, 26, "immer stärker vergrößert", "hk")
    return svg("0 0 660 290", i, "Oberflächenvergrößerung im Dünndarm",
               "Drei Vergrößerungsstufen: Die Wand des Dünndarms hat Falten. Auf den Falten sitzen fingerförmige Darmzotten mit Blutgefäßen. Jede Zelle auf den Zotten trägt winzige Mikrozotten.")


def handtuch():
    i = '<rect class="s f-blau-weich" x="40" y="40" width="200" height="60" rx="6"/>' + text(140, 130, "glatt: kleine Fläche", "hk")
    d = "M340 70 " + " ".join(f"l 10 {-30 if k % 2 == 0 else 30}" for k in range(20))
    i += f'<path class="s" fill="none" stroke-width="3" d="{d}"/>' + text(440, 130, "gefaltet: viel mehr Fläche", "hk")
    i += text(300, 20, "gleicher Platz, ganz unterschiedliche Oberfläche", "hk")
    return svg("0 0 600 150", i, "Falten vergrößern die Oberfläche",
               "Links eine glatte Fläche, rechts eine stark gefaltete Linie auf demselben Platz: Durch Falten wird die Oberfläche viel größer.")


FIGUREN = {
    "naehrstoffe": (naehrstoffe, "Die Nährstoffe in unserer Nahrung und ihre wichtigsten Aufgaben."),
    "nachweise": (nachweise, "Mit einfachen Nachweisen findet man heraus, welche Nährstoffe in einem Lebensmittel stecken."),
    "pyramide": (pyramide, "Die Ernährungspyramide: Von unten nach oben sollte man immer weniger davon essen."),
    "energiewaage": (energiewaage, "Energiezufuhr und Energieverbrauch sollten im Gleichgewicht sein."),
    "verdauungsorgane": (verdauungsorgane, "Die Verdauungsorgane des Menschen (vereinfacht). Der Weg der Nahrung führt vom Mund bis zum After."),
    "zerlegung": (zerlegung, "Bei der Verdauung werden große Nährstoffe in kleine Bausteine zerlegt."),
    "zotte": (zotte, "Falten, Zotten und Mikrozotten vergrößern die Oberfläche des Dünndarms enorm."),
    "handtuch": (handtuch, "Das Prinzip der Oberflächenvergrößerung."),
}


# ---------------------------------------------------------------- Kopfbilder und Symbole
def reihe3_kopf():
    i = (blob(270, 140, 250, 110, "f-gelb-weich", -3)
         + f'<g transform="translate(40 20) scale(0.42)">{koerper()}{"".join(_vd_teile()[k] for k in VD_REIHENFOLGE)}</g>'
         + apfel(300, 90, 1.3) + brot(400, 100, 1.1) + kaese(470, 190, 1.0) + glas(330, 190, 1.1) + moehre(250, 190, 1.0)
         + funkeln(510, 40, 0.9) + funkeln(220, 40, 0.7, "k-rosa"))
    return deko("0 0 540 270", i, "ill kopf-bild")


def kopf(slug):
    h = blob(300, 112, 280, 96, "f-gelb-weich", 2)
    if slug == "01-naehrstoffe":
        i = h + brot(140, 110, 1.4) + butter(250, 120, 1.3) + ei(350, 110, 1.3) + apfel(450, 110, 1.4) + glas(530, 110, 1.1) + funkeln(60, 50, 0.8)
    elif slug == "02-naehrstoffnachweise":
        i = (h + reagenzglas(160, 70, 1.4, "f-blau-weich") + reagenzglas(230, 70, 1.4, "f-gelb-weich") + kartoffel(330, 150, 1.3)
             + '<path class="d" d="M310 146 C 316 136, 336 136, 340 148 C 334 158, 316 158, 310 146 Z" opacity=".85"/>'
             + pipette(360, 90, 1.2, 20) + teststreifen(460, 110, 1.3, "f-gruen") + funkeln(540, 50, 0.8))
    elif slug == "03-ausgewogene-ernaehrung":
        i = h + f'<g transform="translate(130 6) scale(0.56)">{pyramide(False)[pyramide(False).index(">") + 1:-6]}</g>' + apfel(430, 110, 1.5) + moehre(500, 120, 1.2) + glas(380, 140, 1.0) + funkeln(560, 40, 0.8)
    elif slug == "04-weg-der-nahrung":
        i = h + f'<g transform="translate(200 2) scale(0.39)">{koerper()}{"".join(_vd_teile()[k] for k in VD_REIHENFOLGE)}</g>' + apfel(120, 110, 1.4) + pfeil(160, 110, 240, 60, "s k-koralle", 20) + funkeln(500, 50, 0.8)
    elif slug == "05-duenndarm":
        i = h
        for k in range(7):
            x = 170 + k * 42
            i += f'<path class="s f-rosa" d="M{x - 15} 200 V 80 C {x - 15} 56, {x + 15} 56, {x + 15} 80 V 200 Z"/><path class="s2 k-rosa" fill="none" d="M{x - 5} 198 V 84 C {x - 5} 72, {x + 5} 72, {x + 5} 84 V 198"/>'
        i += '<circle class="s2 f-gelb" cx="140" cy="60" r="7"/><circle class="s2 f-gelb" cx="120" cy="90" r="7"/><path class="s2 f-rosa" d="M462 50 h 14 v 14 h -14 z"/>' + funkeln(540, 50, 0.8)
    else:
        i = h + glas(190, 120, 1.5, "f-gelb") + '<rect class="s f-blau" x="290" y="60" width="44" height="110" rx="8"/><path class="s2 f-weiss" d="M296 90 h 32 v 40 h -32 z"/>'
        i += '<path class="s f-weiss" d="M400 120 H 520 V 140 H 400 Z"/><path class="s f-sand" d="M400 120 H 430 V 140 H 400 Z"/>'
        i += '<circle class="s2 k-koralle" fill="none" cx="460" cy="130" r="56" stroke-width="5"/><path class="s2 k-koralle" stroke-width="5" d="M420 170 L 500 90"/>'
    return deko("0 0 600 220", i, "ill lt-kopf")


SYMBOLE = {
    "01-naehrstoffe": brot(32, 34, 0.75),
    "02-naehrstoffnachweise": reagenzglas(32, 4, 0.8, "f-blau-weich"),
    "03-ausgewogene-ernaehrung": "".join(f'<rect class="s2 {f}" x="{32 - n * 4.5 + k * 9:.1f}" y="{50 - st * 10}" width="8" height="9" rx="2"/>'
                                         for st, (n, f, *_r) in enumerate(PYRAMIDE) for k in range(n)),
    "04-weg-der-nahrung": f'<g transform="translate(-2 1) scale(0.115)">{koerper()}{"".join(_vd_teile()[k] for k in VD_REIHENFOLGE)}</g>',
    "05-duenndarm": "".join(f'<path class="s f-rosa" d="M{14 + k * 12} 56 V 22 C {14 + k * 12} 14, {22 + k * 12} 14, {22 + k * 12} 22 V 56 Z"/>' for k in range(4)),
    "06-genussmittel": glas(32, 34, 0.9, "f-gelb") + '<circle class="s2 k-koralle" fill="none" cx="32" cy="32" r="26" stroke-width="3"/><path class="s2 k-koralle" stroke-width="3" d="M14 50 L 50 14"/>',
    "verdauung-modell": f'<g transform="translate(-2 1) scale(0.115)">{koerper()}{"".join(_vd_teile()[k] for k in VD_REIHENFOLGE)}</g><circle class="s2 f-gelb" cx="42" cy="34" r="5"/>',
    "nachweis-labor": reagenzglas(20, 4, 0.75, "f-blau-weich") + teststreifen(46, 30, 0.6, "f-gruen"),
    "zotten-modell": "".join(f'<path class="s f-rosa" d="M{14 + k * 12} 56 V 22 C {14 + k * 12} 14, {22 + k * 12} 14, {22 + k * 12} 22 V 56 Z"/>' for k in range(4)) + lupe_klein(44, 18, 0.6),
}
for _slug, _f in [("r3-naehrstoffe-sortieren", Z.sym_sortieren), ("r3-nachweise-zuordnen", Z.sym_zuordnen), ("r3-pyramide-sortieren", Z.sym_sortieren),
                  ("r3-weg-reihenfolge", Z.sym_reihenfolge), ("r3-verdauung-lueckentext", Z.sym_luecke), ("r3-quiz", Z.sym_quiz),
                  ("r3-fachbegriffe", Z.sym_training), ("r3-organe-zuordnen", Z.sym_zuordnen), ("r3-schreiben", Z.sym_schreiben)]:
    SYMBOLE[_slug] = _f()

Z.SYMBOLE.update(SYMBOLE)
for _slug in ["01-naehrstoffe", "02-naehrstoffnachweise", "03-ausgewogene-ernaehrung", "04-weg-der-nahrung", "05-duenndarm", "06-genussmittel"]:
    Z.KOEPFE[_slug] = (lambda s=_slug: kopf(s))
Z.KOPFBILDER[3] = reihe3_kopf
