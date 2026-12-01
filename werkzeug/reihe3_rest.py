"""Reihe 3: Aufgaben, Übungen, Training und Modellseiten."""
import json
import zeichnungen3 as Z3

AUFGABEN = {
"01-naehrstoffe": [
 ("I", "Nenne die drei Nährstoffgruppen und je zwei Lebensmittel, in denen sie vorkommen.", 4),
 ("I", "Erkläre die Begriffe Betriebsstoff und Baustoff.", 3),
 ("II", "Ordne die Bestandteile deines letzten Frühstücks den Nährstoffgruppen zu.", 4),
 ("II", "Erkläre, warum Kinder und Jugendliche besonders viele Eiweiße brauchen.", 3),
 ("II", "Vergleiche die Nährwerttabellen von zwei Lebensmittelverpackungen (zum Beispiel Vollkornbrot und Chips). Notiere, welcher Nährstoff jeweils den größten Anteil hat.", 5),
 ("III", "Beurteile die Aussage: „Ballaststoffe sind überflüssig, weil sie keine Energie liefern.“", 4),
],
"02-naehrstoffnachweise": [
 ("I", "Beschreibe, wie man Stärke in einer Kartoffel nachweist und woran man das Ergebnis erkennt.", 3),
 ("I", "Nenne die Nachweise für Traubenzucker, Fett und Eiweiß.", 3),
 ("II", "Erkläre, wozu man bei den Nachweisen eine Blindprobe mit Wasser durchführt.", 3),
 ("II", "Plane einen Versuch, mit dem du prüfst, welche Nährstoffe in Milch enthalten sind. Lege dazu eine Protokolltabelle an.", 6),
 ("II", "Erkläre, warum ein Stück Weißbrot nach längerem Kauen süß schmeckt.", 3),
 ("III", "Ein Mitschüler meint: „Der Fleck auf dem Papier zeigt Fett, das sieht man sofort.“ Nimm Stellung und erkläre, worauf man achten muss.", 4),
],
"03-ausgewogene-ernaehrung": [
 ("I", "Beschreibe den Aufbau der Ernährungspyramide.", 4),
 ("I", "Nenne drei Getränke, die gut als Durstlöscher geeignet sind, und drei, die viel Zucker enthalten.", 3),
 ("II", "Erkläre mithilfe der Energiewaage, wie Übergewicht entstehen kann.", 4),
 ("II", "Stelle für einen Schultag einen ausgewogenen Speiseplan mit Frühstück, Pausenbrot, Mittagessen und Abendessen zusammen. Begründe deine Auswahl mit der Ernährungspyramide.", 8),
 ("III", "Beurteile die Aussage: „Pizza ist ungesund und sollte verboten werden.“", 4),
],
"04-weg-der-nahrung": [
 ("I", "Nenne die Verdauungsorgane in der Reihenfolge, in der die Nahrung sie durchläuft.", 3),
 ("I", "Beschreibe die Aufgaben von Mund und Magen bei der Verdauung.", 4),
 ("II", "Erkläre, warum die Speiseröhre auch im Handstand funktioniert.", 2),
 ("II", "Erkläre die Aufgaben von Leber, Gallenblase und Bauchspeicheldrüse, obwohl die Nahrung nicht durch sie hindurchgeht.", 4),
 ("II", "Erkläre, warum gründliches Kauen die Verdauung erleichtert.", 3),
 ("III", "Beurteile, ob „Schlingen“ beim Essen (sehr schnelles Essen ohne Kauen) gesund ist.", 3),
],
"05-duenndarm": [
 ("I", "Nenne die Bausteine, in die Stärke, Eiweiße und Fette zerlegt werden.", 3),
 ("I", "Beschreibe den Bau der Dünndarmwand.", 3),
 ("II", "Erkläre, warum die Nährstoffe zerlegt werden müssen, bevor sie ins Blut gelangen können.", 3),
 ("II", "Erkläre mithilfe des Prinzips der Oberflächenvergrößerung, warum die Darmzotten wichtig sind.", 4),
 ("II", "Beschreibe den Modellversuch mit dem Teebeutel und erkläre, was die einzelnen Teile des Modells darstellen.", 5),
 ("III", "Bewerte das Teebeutel-Modell: Was zeigt es gut, wo unterscheidet es sich vom echten Dünndarm?", 4),
],
"06-genussmittel": [
 ("I", "Nenne drei schädliche Stoffe im Tabakrauch und ihre Wirkung.", 3),
 ("I", "Beschreibe, was das Jugendschutzgesetz zu Tabak und Alkohol regelt.", 3),
 ("II", "Erkläre, warum Alkohol für Kinder und Jugendliche besonders gefährlich ist.", 3),
 ("II", "Entwerft in Gruppen ein Plakat, das Jüngere über die Gefahren von E-Zigaretten oder Energydrinks informiert.", 0),
 ("III", "Deine beste Freundin bietet dir auf einer Party eine E-Zigarette an. Schreibe auf, wie du reagieren könntest, und begründe.", 4),
],
}

UEBUNGEN = [
{
"slug": "r3-naehrstoffe-sortieren",
"titel": "Sortieren: Welcher Nährstoff überwiegt?",
"kurz": "Lebensmittel ihrem Hauptnährstoff zuordnen",
"typ": "sortieren",
"anleitung": "Ordne jedes Lebensmittel dem Nährstoff zu, der darin am meisten vorkommt. Prüfen kannst du, wenn alles zugeordnet ist.",
"daten": {"kategorien": ["Kohlenhydrate", "Fette", "Eiweiße"], "eintraege": [
 {"text": "Nudeln", "kategorie": "Kohlenhydrate"},
 {"text": "Reis", "kategorie": "Kohlenhydrate"},
 {"text": "Kartoffeln", "kategorie": "Kohlenhydrate"},
 {"text": "Zucker", "kategorie": "Kohlenhydrate"},
 {"text": "Butter", "kategorie": "Fette"},
 {"text": "Speiseöl", "kategorie": "Fette"},
 {"text": "Speck", "kategorie": "Fette"},
 {"text": "Hähnchenbrust", "kategorie": "Eiweiße"},
 {"text": "Magerquark", "kategorie": "Eiweiße"},
 {"text": "Eiklar (das Weiße vom Ei)", "kategorie": "Eiweiße"},
 {"text": "Thunfisch", "kategorie": "Eiweiße"}
]}
},
{
"slug": "r3-nachweise-zuordnen",
"titel": "Zuordnen: Nährstoffnachweise",
"kurz": "Nachweismittel und Ergebnisse den Nährstoffen zuordnen",
"typ": "zuordnen",
"anleitung": "Wähle für jeden Nachweis das passende Ergebnis. Prüfen kannst du, wenn alles zugeordnet ist.",
"daten": {"paare": [
 {"links": "Stärke + Iod-Kaliumiodid-Lösung", "rechts": "Färbung blau-schwarz"},
 {"links": "Traubenzucker + Glucose-Teststreifen", "rechts": "Testfeld des Zuckerstreifens ändert die Farbe"},
 {"links": "Fett + Papier", "rechts": "durchscheinender Fleck bleibt nach dem Trocknen"},
 {"links": "Eiweiß + Eiweiß-Teststreifen", "rechts": "Testfeld des Eiweißstreifens ändert die Farbe"},
 {"links": "Blindprobe mit Wasser", "rechts": "zeigt, wie ein negatives Ergebnis aussieht"}
]}
},
{
"slug": "r3-pyramide-sortieren",
"titel": "Sortieren: Die Ernährungspyramide",
"kurz": "Lebensmittel den Bereichen der Pyramide zuordnen",
"typ": "sortieren",
"anleitung": "Wie viel davon sollte man essen oder trinken? Ordne jedes Lebensmittel zu.",
"daten": {"kategorien": ["reichlich (grün)", "mäßig (gelb)", "sparsam (rot)"], "eintraege": [
 {"text": "Mineralwasser", "kategorie": "reichlich (grün)"},
 {"text": "Paprika", "kategorie": "reichlich (grün)"},
 {"text": "Äpfel", "kategorie": "reichlich (grün)"},
 {"text": "Vollkornbrot", "kategorie": "reichlich (grün)"},
 {"text": "Joghurt", "kategorie": "mäßig (gelb)"},
 {"text": "Fischstäbchen", "kategorie": "mäßig (gelb)"},
 {"text": "Butter", "kategorie": "mäßig (gelb)"},
 {"text": "Gummibärchen", "kategorie": "sparsam (rot)"},
 {"text": "Kartoffelchips", "kategorie": "sparsam (rot)"},
 {"text": "Cola", "kategorie": "sparsam (rot)"}
]}
},
{
"slug": "r3-weg-reihenfolge",
"titel": "Reihenfolge: Der Weg der Nahrung",
"kurz": "Die Stationen vom Mund bis zum After ordnen",
"typ": "reihenfolge",
"anleitung": "Bringe die Stationen in die Reihenfolge, in der ein Bissen sie durchläuft.",
"daten": {"schritte": [
 "Mund: Zähne zerkleinern, Speichel beginnt die Stärke zu zerlegen.",
 "Speiseröhre: Muskeln schieben den Bissen nach unten.",
 "Magen: Magensaft tötet Keime ab und beginnt die Eiweiße zu zerlegen.",
 "Dünndarm: Alle Nährstoffe werden zerlegt und ins Blut aufgenommen.",
 "Dickdarm: Dem Rest wird Wasser entzogen.",
 "Enddarm und After: Der Kot wird ausgeschieden."
]}
},
{
"slug": "r3-verdauung-lueckentext",
"titel": "Lückentext: Verdauung und Dünndarm",
"kurz": "Verdauungssäfte, Zerlegung und Darmzotten",
"typ": "lueckentext",
"anleitung": "Fülle die Lücken mit den Wörtern aus dem Wortspeicher. Groß- und Kleinschreibung ist egal.",
"daten": {"text": "<p>Im Mund beginnt der [[Speichel]], die Stärke zu zerlegen. Im Magen tötet die [[Salzsäure]] Krankheitserreger ab, und die Zerlegung der [[Eiweiße]] beginnt. Im Dünndarm zerteilt die [[Galle]] das Fett in kleine Tröpfchen. Sie wird in der [[Leber]] gebildet. Der Saft der [[Bauchspeicheldrüse]] zerlegt alle drei Nährstoffe.</p><p>Stärke wird dabei in [[Traubenzucker]] zerlegt. Die kleinen Bausteine gelangen durch die Darmwand ins [[Blut]]. Falten, [[Darmzotten]] und Mikrozotten vergrößern die Oberfläche des Dünndarms. Dieses Prinzip heißt [[Oberflächenvergrößerung]]. Im [[Dickdarm]] wird dem Rest Wasser entzogen.</p>"}
},
{
"slug": "r3-quiz",
"titel": "Quiz: Nahrung und Verdauung",
"kurz": "12 Fragen quer durch die ganze Reihe",
"typ": "quiz",
"anleitung": "Klicke jeweils auf die Antwort, die du für richtig hältst. Du bekommst sofort eine Rückmeldung.",
"daten": {"fragen": [
 {"frage": "Welcher Nährstoff ist vor allem ein Baustoff?", "optionen": ["Eiweiß", "Stärke", "Zucker", "Fett"], "richtig": 0, "erklaerung": "Eiweiße braucht der Körper zum Aufbau von Muskeln, Haut und Zellen."},
 {"frage": "Welcher Nährstoff liefert pro Gramm am meisten Energie?", "optionen": ["Fett", "Kohlenhydrate", "Eiweiß", "Vitamine"], "richtig": 0, "erklaerung": "Fett liefert mehr als doppelt so viel Energie wie Kohlenhydrate oder Eiweiß."},
 {"frage": "Was liefern Ballaststoffe?", "optionen": ["keine Energie, aber sie halten den Darm in Schwung", "besonders viel Energie", "Eiweißbausteine", "Vitamin C"], "richtig": 0, "erklaerung": "Der Körper kann sie nicht verdauen, sie sind trotzdem wichtig."},
 {"frage": "Woran erkennt man Stärke beim Nachweis mit Iod-Kaliumiodid-Lösung?", "optionen": ["blau-schwarze Färbung", "durchscheinender Fleck", "rote Färbung", "Schaum"], "richtig": 0, "erklaerung": "Ohne Stärke bleibt die Lösung braun."},
 {"frage": "Wie weist man Fett nach?", "optionen": ["mit der Fettfleckprobe auf Papier", "mit Iod-Kaliumiodid-Lösung", "mit einem Glucose-Teststreifen", "durch Erhitzen"], "richtig": 0, "erklaerung": "Ein durchscheinender Fleck bleibt auch nach dem Trocknen."},
 {"frage": "Was steht in der Ernährungspyramide ganz unten?", "optionen": ["Getränke", "Süßigkeiten", "Fette und Öle", "Fleisch und Fisch"], "richtig": 0, "erklaerung": "Davon sollte man am meisten zu sich nehmen."},
 {"frage": "Wo beginnt die Verdauung der Stärke?", "optionen": ["im Mund", "im Magen", "im Dickdarm", "in der Leber"], "richtig": 0, "erklaerung": "Der Speichel zerlegt Stärke in Zucker."},
 {"frage": "Welche Aufgabe hat die Salzsäure im Magen?", "optionen": ["Sie tötet Krankheitserreger ab.", "Sie zerteilt Fett in Tröpfchen.", "Sie entzieht Wasser.", "Sie macht den Bissen gleitfähig."], "richtig": 0, "erklaerung": "Außerdem hilft sie bei der Zerlegung der Eiweiße."},
 {"frage": "Wo wird die Gallenflüssigkeit gebildet?", "optionen": ["in der Leber", "in der Gallenblase", "im Magen", "in der Bauchspeicheldrüse"], "richtig": 0, "erklaerung": "Die Gallenblase speichert sie nur."},
 {"frage": "In welchem Organ gelangen die meisten Nährstoffbausteine ins Blut?", "optionen": ["im Dünndarm", "im Magen", "im Dickdarm", "in der Speiseröhre"], "richtig": 0, "erklaerung": "Seine Darmzotten bieten eine riesige Oberfläche."},
 {"frage": "Welche Hauptaufgabe hat der Dickdarm?", "optionen": ["Er entzieht dem Speisebrei Wasser.", "Er zerlegt Eiweiße.", "Er bildet Galle.", "Er zerkleinert die Nahrung."], "richtig": 0, "erklaerung": "Dadurch wird der Rest fester."},
 {"frage": "Welcher Stoff im Tabak macht abhängig?", "optionen": ["Nikotin", "Teer", "Koffein", "Kohlenstoffmonoxid"], "richtig": 0, "erklaerung": "Nikotin ist ein Nervengift, das sehr schnell abhängig macht."}
]}
},
]

TRAINING = [
{
"slug": "r3-fachbegriffe",
"titel": "Fachbegriffe: Nahrung und Verdauung",
"kurz": "Die wichtigsten Begriffe der Reihe zuordnen",
"typ": "zuordnen",
"anleitung": "Wähle für jeden Fachbegriff die passende Erklärung. Die Lösung kannst du ansehen, sobald alles zugeordnet ist.",
"daten": {"paare": [
 {"links": "Nährstoffe", "rechts": "Kohlenhydrate, Fette und Eiweiße"},
 {"links": "Betriebsstoff", "rechts": "Stoff, der dem Körper Energie liefert"},
 {"links": "Baustoff", "rechts": "Stoff, aus dem der Körper Zellen aufbaut"},
 {"links": "Ballaststoffe", "rechts": "unverdauliche Pflanzenfasern, gut für den Darm"},
 {"links": "Verdauung", "rechts": "Zerlegung der Nährstoffe in kleine Bausteine"},
 {"links": "Speichel", "rechts": "macht die Nahrung gleitfähig und zerlegt Stärke"},
 {"links": "Galle", "rechts": "zerteilt Fett in winzige Tröpfchen"},
 {"links": "Darmzotten", "rechts": "fingerförmige Ausstülpungen der Dünndarmwand"},
 {"links": "Oberflächenvergrößerung", "rechts": "durch Falten und Ausstülpungen wird die Fläche größer"},
 {"links": "Nikotin", "rechts": "Nervengift im Tabak, das abhängig macht"}
]}
},
{
"slug": "r3-organe-zuordnen",
"titel": "Zuordnen: Verdauungsorgane und ihre Aufgaben",
"kurz": "Jedem Organ seine Aufgabe zuordnen",
"typ": "zuordnen",
"anleitung": "Ordne jedem Verdauungsorgan seine wichtigste Aufgabe zu.",
"daten": {"paare": [
 {"links": "Mund", "rechts": "zerkleinern und mit Speichel vermischen"},
 {"links": "Speiseröhre", "rechts": "transportiert den Bissen in den Magen"},
 {"links": "Magen", "rechts": "durchknetet den Brei, Salzsäure tötet Keime"},
 {"links": "Leber", "rechts": "bildet Gallenflüssigkeit"},
 {"links": "Gallenblase", "rechts": "speichert Gallenflüssigkeit"},
 {"links": "Bauchspeicheldrüse", "rechts": "bildet Verdauungssaft für alle drei Nährstoffe"},
 {"links": "Dünndarm", "rechts": "Nährstoffbausteine gelangen ins Blut"},
 {"links": "Dickdarm", "rechts": "entzieht dem Rest Wasser"}
]}
},
{
"slug": "r3-schreiben",
"titel": "Schreibtraining: Erklären in ganzen Sätzen",
"kurz": "Den Weg der Stärke und die Darmzotten erklären",
"typ": "schreiben",
"anleitung": "Beantworte die Aufgaben in ganzen Sätzen. Erst wenn du genug geschrieben hast, kannst du deinen Text mit einer Musterlösung vergleichen.",
"daten": {"aufgaben": [
 {"frage": "Beschreibe den Weg der Stärke aus einem Stück Brot vom Mund bis in eine Muskelzelle. Verwende die Begriffe Speichel, Traubenzucker, Dünndarm, Blut und Blutkreislauf.",
  "hinweis": "Tipp: Gehe Station für Station vor und erkläre jeweils, was mit der Stärke passiert.",
  "minWoerter": 40,
  "checkliste": ["Ich habe beschrieben, dass der Speichel im Mund die Zerlegung beginnt.", "Ich habe den Weg über Speiseröhre und Magen genannt.", "Ich habe erklärt, dass die Stärke im Dünndarm vollständig in Traubenzucker zerlegt wird.", "Ich habe beschrieben, dass der Traubenzucker durch die Darmwand ins Blut gelangt.", "Ich habe den Transport mit dem Blutkreislauf zur Muskelzelle erklärt."],
  "muster": "Im Mund wird das Brot von den Zähnen zerkleinert und mit Speichel vermischt. Der Speichel beginnt, die Stärke in Zuckerbausteine zu zerlegen. Danach gelangt der Bissen durch die Speiseröhre in den Magen. Dort wird er durchgeknetet. Im Dünndarm wird die Stärke mithilfe des Bauchspeichels und des Darmsafts vollständig in Traubenzucker zerlegt. Die kleinen Traubenzuckerteilchen gelangen durch die Wand des Dünndarms in die Blutgefäße der Darmzotten. Mit dem Blutkreislauf werden sie durch den ganzen Körper transportiert und gelangen so auch in eine Muskelzelle. Dort liefern sie Energie für die Bewegung."},
 {"frage": "Erkläre, wie der Dünndarm gebaut ist und warum er so viele Nährstoffe in kurzer Zeit aufnehmen kann.",
  "hinweis": "Tipp: Nenne Falten, Darmzotten und Mikrozotten und verwende den Begriff Oberflächenvergrößerung.",
  "minWoerter": 35,
  "checkliste": ["Ich habe die Falten der Darmwand genannt.", "Ich habe die Darmzotten mit ihren Blutgefäßen beschrieben.", "Ich habe die Mikrozotten erwähnt.", "Ich habe das Prinzip der Oberflächenvergrößerung erklärt.", "Ich habe erklärt, warum eine große Fläche die Aufnahme beschleunigt."],
  "muster": "Die Innenwand des Dünndarms ist nicht glatt, sondern liegt in vielen Falten. Auf den Falten sitzen Millionen kleiner, fingerförmiger Darmzotten. In jeder Zotte verlaufen feine Blutgefäße. Die Zellen auf den Zotten tragen außerdem noch winzige Mikrozotten. Dadurch wird die innere Oberfläche des Dünndarms viele hundert Mal größer. Dieses Prinzip heißt Oberflächenvergrößerung. Weil die Fläche so groß ist, können viele Nährstoffbausteine gleichzeitig durch die Darmwand ins Blut gelangen. So werden die Nährstoffe in kurzer Zeit aufgenommen."}
]}
},
]

# ---------------------------------------------------------------- Modellseiten
_vd_info = "".join(f'<li data-teil="{k}"><strong>{n}</strong>: {t}</li>' for k, n, t in Z3.VD_TEILE)
_reise = [
    {"teil": "mund", "titel": "Mund", "text": "Die Zähne zerkleinern das Brot, die Zunge vermischt es mit Speichel. Der Speichel beginnt, die Stärke zu zerlegen.", "n": ["wird angedaut", "unverändert", "unverändert"]},
    {"teil": "speiseroehre", "titel": "Speiseröhre", "text": "Beim Schlucken verschließt der Kehldeckel die Luftröhre. Die Muskeln der Speiseröhre schieben den Bissen wellenartig nach unten.", "n": ["wird angedaut", "unverändert", "unverändert"]},
    {"teil": "magen", "titel": "Magen", "text": "Der Magen knetet den Brei einige Stunden lang. Salzsäure tötet Keime ab, die Zerlegung der Eiweiße beginnt.", "n": ["angedaut", "wird angedaut", "unverändert"]},
    {"teil": "duenndarm", "titel": "Dünndarm", "text": "Galle aus Leber und Gallenblase zerteilt das Fett. Bauchspeichel und Darmsaft zerlegen alle Nährstoffe in kleine Bausteine. Diese gelangen durch die Darmzotten ins Blut.", "n": ["zerlegt, ins Blut", "zerlegt, ins Blut", "zerlegt, ins Blut"]},
    {"teil": "dickdarm", "titel": "Dickdarm", "text": "Übrig sind vor allem Ballaststoffe und Wasser. Der Dickdarm entzieht dem Brei Wasser, Bakterien bauen einen Teil der Ballaststoffe ab.", "n": ["aufgenommen", "aufgenommen", "aufgenommen"]},
    {"teil": "enddarm", "titel": "Enddarm", "text": "Der eingedickte Rest sammelt sich als Kot im Enddarm.", "n": ["aufgenommen", "aufgenommen", "aufgenommen"]},
    {"teil": "after", "titel": "After", "text": "Beim Toilettengang wird der Kot ausgeschieden. Die Reise hat insgesamt etwa ein bis drei Tage gedauert.", "n": ["aufgenommen", "aufgenommen", "aufgenommen"]},
]

VERDAUUNG = f"""
<p class="lead">Erkunde die Verdauungsorgane, begleite einen Bissen Brot auf seiner Reise durch den Körper oder teste dich im Suchspiel.</p>
<div class="modell vd-modell" id="vd">
  <div class="wahl" role="group" aria-label="Modus wählen">
    <button type="button" data-modus="erkunden" aria-pressed="true">Erkunden</button>
    <button type="button" data-modus="reise" aria-pressed="false">Reise eines Bissens</button>
    <button type="button" data-modus="suchen" aria-pressed="false">Suchspiel</button>
  </div>
  <div class="sk-flaeche">
    {Z3.verdauungsorgane(beschriften=False, interaktiv=True)}
    <div class="schritt-text" aria-live="polite">
      <h3 id="vd-titel">Tippe auf ein Organ</h3>
      <p id="vd-erkl">Du kannst auch mit der Tab-Taste von Organ zu Organ springen und mit der Eingabetaste auswählen.</p>
      <table class="vd-naehr" id="vd-naehr" hidden>
        <thead><tr><th>Nährstoff</th><th>Zustand</th></tr></thead>
        <tbody><tr><th>Stärke</th><td></td></tr><tr><th>Eiweiß</th><td></td></tr><tr><th>Fett</th><td></td></tr></tbody>
      </table>
      <div class="knopfreihe" id="vd-knoepfe" hidden>
        <button type="button" class="knopf leise" id="vd-zurueck">Zurück</button>
        <button type="button" class="knopf" id="vd-weiter">Weiter</button>
      </div>
      <p id="vd-stand" class="legende"></p>
    </div>
  </div>
</div>
<details class="vd-liste"><summary>Alle Organe als Liste</summary><ul>{_vd_info}</ul></details>
<script type="application/json" id="vd-daten">{json.dumps({"reise": _reise, "punkte": Z3.VD_PUNKTE}, ensure_ascii=False)}</script>
<h2>Arbeitsaufträge</h2>
<ol>
  <li>Erkunde alle Organe. Lege eine Tabelle mit zwei Spalten an: Organ und Aufgabe.</li>
  <li>Begleite den Bissen auf seiner Reise. Notiere, wo die Zerlegung von Stärke, Eiweiß und Fett jeweils beginnt.</li>
  <li>Leber, Gallenblase und Bauchspeicheldrüse liegen nicht auf dem Weg der Nahrung. Erkläre, warum sie trotzdem zu den Verdauungsorganen gehören.</li>
  <li>Spiele das Suchspiel, bis du alle zehn Organe ohne Fehler findest.</li>
</ol>
<h3>Grenzen des Modells</h3>
<p>Die Organe sind stark vereinfacht und nicht in der echten Größe gezeichnet. In Wirklichkeit liegen sie dicht gepackt und teilweise hintereinander, die Bauchspeicheldrüse zum Beispiel hinter dem Magen. Der Dünndarm ist viel länger und liegt in sehr vielen Schlingen.</p>
"""

_lm = [
    # Schlüssel, Name, Stärke, Traubenzucker, Fett, Eiweiß
    ("kartoffel", "Kartoffel", 1, 0, 0, 0),
    ("nudeln", "Nudeln (gekocht)", 1, 0, 0, 0),
    ("traubensaft", "Traubensaft", 0, 1, 0, 0),
    ("apfel", "Apfel", 0, 1, 0, 0),
    ("butter", "Butter", 0, 0, 1, 0),
    ("walnuss", "Walnuss", 0, 0, 1, 1),
    ("eiklar", "Eiklar", 0, 0, 0, 1),
    ("milch", "Milch", 0, 0, 1, 1),
    ("wasser", "Wasser (Blindprobe)", 0, 0, 0, 0),
]
_tests = [("staerke", "Stärke: Iod-Lösung"), ("zucker", "Traubenzucker: Teststreifen"), ("fett", "Fett: Fettfleckprobe"), ("eiweiss", "Eiweiß: Teststreifen")]
_lb_daten = {"lm": {k: {"name": n, "erg": [a, b, c, d]} for k, n, a, b, c, d in _lm}, "tests": [k for k, _ in _tests]}
_kopf = "".join(f"<th>{n.split(':')[0]}</th>" for _, n in _tests)
_zeilen = "".join(f'<tr><th>{n}</th>' + "".join(f'<td data-lm="{k}" data-test="{t}"></td>' for t, _ in _tests) + "</tr>" for k, n, *_ in _lm)

LABOR = f"""
<p class="lead">Im virtuellen Labor testest du Lebensmittel auf Stärke, Traubenzucker, Fett und Eiweiß. Wähle ein Lebensmittel und einen Nachweis und führe den Versuch durch. Die Ergebnisse landen in deiner Protokolltabelle.</p>
<div class="modell" id="lb">
  <p class="legende">1. Lebensmittel wählen</p>
  <div class="wahl" role="group" aria-label="Lebensmittel wählen">{''.join(f'<button type="button" data-lm="{k}" aria-pressed="{"true" if i == 0 else "false"}">{n}</button>' for i, (k, n, *_) in enumerate(_lm))}</div>
  <p class="legende">2. Nachweis wählen</p>
  <div class="wahl" role="group" aria-label="Nachweis wählen">{''.join(f'<button type="button" data-test="{k}" aria-pressed="{"true" if i == 0 else "false"}">{n}</button>' for i, (k, n) in enumerate(_tests))}</div>
  <div class="knopfreihe"><button type="button" class="knopf" id="lb-los">Versuch durchführen</button></div>
  <svg id="lb-bild" class="ill" viewBox="0 0 520 200" role="img" aria-label="Versuchsaufbau"></svg>
  <p id="lb-text" class="schritt-text" aria-live="polite">Wähle ein Lebensmittel und einen Nachweis.</p>
  <h3>Protokoll</h3>
  <div class="tabelle-scroll"><table class="lb-tabelle" id="lb-tabelle"><thead><tr><th>Lebensmittel</th>{_kopf}</tr></thead><tbody>{_zeilen}</tbody></table></div>
  <p class="legende">+ = Nährstoff nachgewiesen, − = nicht nachgewiesen. Die Auswertung kannst du ansehen, wenn deine Tabelle vollständig ist.</p>
  <div class="knopfreihe"><button type="button" class="knopf leise" id="lb-auswertung" disabled>Auswertung ansehen</button></div>
  <div id="lb-ergebnis" hidden></div>
</div>
<script type="application/json" id="lb-daten">{json.dumps(_lb_daten, ensure_ascii=False)}</script>
<h2>Arbeitsaufträge</h2>
<ol>
  <li>Führe alle Nachweise mit allen Lebensmitteln durch, bis deine Protokolltabelle vollständig ist.</li>
  <li>Erkläre, wozu die Blindprobe mit Wasser dient.</li>
  <li>Milch enthält Milchzucker. Erkläre, warum der Traubenzucker-Teststreifen trotzdem nichts anzeigt.</li>
  <li>Vergleiche Kartoffel und Apfel. Beide enthalten Kohlenhydrate. Worin unterscheiden sie sich?</li>
</ol>
<h3>Grenzen des Modells</h3>
<p>Im echten Versuch sind die Ergebnisse nicht immer so eindeutig. Viele Lebensmittel enthalten kleine Mengen weiterer Nährstoffe, die einen schwachen Farbumschlag zeigen können. Unreife Äpfel enthalten zum Beispiel auch etwas Stärke. Die Farben der Teststreifen hängen vom Hersteller ab.</p>
"""

ZOTTEN = """
<p class="lead">Wie stark vergrößern Falten, Darmzotten und Mikrozotten die Oberfläche des Dünndarms? Schalte die Stufen nacheinander dazu und beobachte, wie viel Fläche für die Aufnahme der Nährstoffe zur Verfügung steht.</p>
<div class="modell" id="zo">
  <div class="wahl" role="group" aria-label="Stufe wählen">
    <button type="button" data-stufe="0" aria-pressed="true">glatter Schlauch</button>
    <button type="button" data-stufe="1" aria-pressed="false">+ Falten</button>
    <button type="button" data-stufe="2" aria-pressed="false">+ Darmzotten</button>
    <button type="button" data-stufe="3" aria-pressed="false">+ Mikrozotten</button>
  </div>
  <div class="zo-flaeche">
    <svg id="zo-wand" class="ill" viewBox="0 0 300 200" role="img" aria-label="Querschnitt der Darmwand"></svg>
    <svg id="zo-raster" class="ill" viewBox="0 0 300 200" role="img" aria-label="Fläche als Kästchen"></svg>
  </div>
  <div class="schritt-text" aria-live="polite"><h3 id="zo-titel"></h3><p id="zo-text"></p></div>
</div>
<h2>Arbeitsaufträge</h2>
<ol>
  <li>Schalte die Stufen nacheinander ein. Notiere jeweils, wie oft die Fläche vergrößert wird.</li>
  <li>Erkläre, warum eine große Oberfläche dazu führt, dass Nährstoffe schneller ins Blut gelangen.</li>
  <li>Finde zwei weitere Beispiele für Oberflächenvergrößerung im Alltag oder in der Natur.</li>
</ol>
<h3>Grenzen des Modells</h3>
<p>Die Zahlen sind gerundete Durchschnittswerte, und jedes Kästchen steht für eine gleich große Fläche. Mikrozotten sind so winzig, dass man sie nur mit dem Elektronenmikroskop sieht. Die Zeichnung der Darmwand ist nicht maßstabsgetreu.</p>
"""

MODELLE = [
 {"slug": "verdauung-modell", "titel": "Modell: Der Weg der Nahrung", "kurz": "Organe erkunden, einen Bissen begleiten, Suchspiel", "inhalt": VERDAUUNG, "skripte": ["assets/reihe3.js"]},
 {"slug": "nachweis-labor", "titel": "Modell: Das Nährstofflabor", "kurz": "Lebensmittel testen und ein Protokoll führen", "inhalt": LABOR, "skripte": ["assets/reihe3.js"]},
 {"slug": "zotten-modell", "titel": "Modell: Oberflächenvergrößerung", "kurz": "Falten, Zotten und Mikrozotten zuschalten", "inhalt": ZOTTEN, "skripte": ["assets/reihe3.js"]},
]
