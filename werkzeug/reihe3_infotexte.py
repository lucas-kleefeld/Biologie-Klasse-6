"""Reihe 3: Kurze Infotexte zu den Nährstoffgruppen (Grundlage für Präsentationen)."""
import zeichnungen as Z
from zeichnungen import apfel, tropfen
from zeichnungen3 import brot, kartoffel, butter, oel, nuss, ei, fisch, bohne, moehre, glas, milch

INFOTEXTE = [
{
"slug": "kohlenhydrate",
"titel": "Kohlenhydrate",
"kurz": "Zucker und Stärke: der wichtigste Energielieferant",
"symbol": brot(32, 34, 0.75),
"inhalt": """
<p class="lead">Kohlenhydrate sind der wichtigste Energielieferant für deinen Körper. Ohne sie könntest du nicht rennen, spielen oder gut nachdenken.</p>

<h2>Was sind Kohlenhydrate?</h2>
<p>Es gibt zwei wichtige Arten:</p>
<ul>
  <li><strong>Zucker</strong>, zum Beispiel Traubenzucker oder Haushaltszucker. Er schmeckt süß.</li>
  <li><strong>Stärke</strong>. Sie besteht aus vielen Zuckerbausteinen, wie eine lange Perlenkette. Stärke schmeckt nicht süß.</li>
</ul>

<h2>Wo stecken sie drin?</h2>
<ul>
  <li>Stärke: Brot, Nudeln, Reis, Kartoffeln, Haferflocken</li>
  <li>Zucker: Obst, Honig, Süßigkeiten, Limonade</li>
</ul>

<h2>Wozu braucht der Körper sie?</h2>
<ul>
  <li>Sie liefern <strong>Energie</strong> für Muskeln, Herz und alle anderen Organe.</li>
  <li>Dein <strong>Gehirn</strong> braucht Traubenzucker, um gut zu arbeiten.</li>
  <li>Etwa die Hälfte deiner Energie sollte aus Kohlenhydraten kommen.</li>
</ul>

<h2>Gut zu wissen</h2>
<ul>
  <li>Zucker geht sehr schnell ins Blut. Die Energie ist aber auch schnell wieder weg.</li>
  <li>Stärke aus <strong>Vollkornbrot</strong> oder Haferflocken wird langsam zerlegt. Du bleibst lange satt und hast lange Energie.</li>
  <li>Zu viel Zucker schadet den Zähnen (Karies) und kann zu Übergewicht führen.</li>
</ul>

<div class="wusstest"><strong>Wusstest du?</strong>
<p>Kaust du ein Stück Brot lange, schmeckt es plötzlich süß. Der Speichel zerlegt die Stärke im Mund schon in Zucker.</p></div>

<div class="merke"><strong>Das Wichtigste</strong>
<p>Kohlenhydrate (Zucker und Stärke) sind der wichtigste Energielieferant. Am besten sind Vollkornprodukte, denn sie machen lange satt.</p></div>

<div class="wusstest"><strong>Ideen für deine Präsentation</strong>
<p>Zeige Fotos von Lebensmitteln mit Stärke und mit Zucker. Zeige den Stärkenachweis mit Iod-Lösung: Die Kartoffel färbt sich blau-schwarz.</p></div>
"""
},
{
"slug": "fette",
"titel": "Fette",
"kurz": "Viel Energie, Energiespeicher und Wärmeschutz",
"symbol": butter(32, 36, 0.8),
"inhalt": """
<p class="lead">Fette enthalten sehr viel Energie. Der Körper braucht sie, aber nicht zu viel davon.</p>

<h2>Wo stecken sie drin?</h2>
<ul>
  <li>Sichtbare Fette: Butter, Margarine, Öl</li>
  <li>Versteckte Fette: Käse, Wurst, Nüsse, Chips, Pommes, Schokolade, Kuchen</li>
</ul>

<h2>Wozu braucht der Körper sie?</h2>
<ul>
  <li>Fette liefern <strong>sehr viel Energie</strong>, mehr als doppelt so viel wie Kohlenhydrate oder Eiweiße.</li>
  <li>Sie sind ein <strong>Energiespeicher</strong>. Was der Körper nicht braucht, speichert er als Fettpolster.</li>
  <li>Fett unter der Haut schützt vor <strong>Kälte</strong>.</li>
  <li>Fett <strong>polstert</strong> Organe wie die Nieren und schützt sie vor Stößen.</li>
  <li>Manche Vitamine (A, D, E und K) kann der Körper nur zusammen mit Fett aufnehmen.</li>
</ul>

<h2>Gut zu wissen</h2>
<ul>
  <li>Pflanzliche Öle wie <strong>Rapsöl</strong> oder Olivenöl und Nüsse sind besonders gesund.</li>
  <li>In Chips, Pommes und Wurst steckt viel verstecktes Fett.</li>
  <li>Zu viel Fett führt zu <strong>Übergewicht</strong>.</li>
</ul>

<div class="wusstest"><strong>Wusstest du?</strong>
<p>Ein Gramm Fett liefert etwa 37 Kilojoule. Ein Gramm Zucker liefert nur etwa 17 Kilojoule.</p></div>

<div class="merke"><strong>Das Wichtigste</strong>
<p>Fette liefern besonders viel Energie, speichern Energie und schützen vor Kälte. Gesund sind vor allem pflanzliche Öle und Nüsse. Zu viel Fett macht dick.</p></div>

<div class="wusstest"><strong>Ideen für deine Präsentation</strong>
<p>Zeige die Fettfleckprobe: Reibe Chips oder Nüsse auf Papier. Es bleibt ein durchscheinender Fleck. Vergleiche auf Verpackungen, wie viel Fett in verschiedenen Snacks steckt.</p></div>
"""
},
{
"slug": "eiweisse",
"titel": "Eiweiße",
"kurz": "Der wichtigste Baustoff für Muskeln, Haut und Haare",
"symbol": ei(32, 34, 0.8),
"inhalt": """
<p class="lead">Eiweiße sind die Baustoffe deines Körpers. Aus ihnen baut er Muskeln, Haut, Haare und alle Zellen. Das Fachwort ist <span class="fachwort">Proteine</span>.</p>

<h2>Wo stecken sie drin?</h2>
<ul>
  <li>Tierische Lebensmittel: Fleisch, Fisch, Eier, Milch, Joghurt, Käse</li>
  <li>Pflanzliche Lebensmittel: Bohnen, Linsen, Erbsen, Nüsse, Vollkorn, Tofu</li>
</ul>

<h2>Wozu braucht der Körper sie?</h2>
<ul>
  <li>Eiweiße sind <strong>Baustoffe</strong> für Muskeln, Haut, Haare und Fingernägel.</li>
  <li>Der Körper braucht sie, um zu <strong>wachsen</strong> und um Wunden zu heilen.</li>
  <li>Auch die <strong>Verdauungssäfte</strong> und viele Abwehrstoffe gegen Krankheiten bestehen aus Eiweiß.</li>
</ul>

<h2>Gut zu wissen</h2>
<ul>
  <li>Kinder und Jugendliche brauchen viel Eiweiß, weil sie noch wachsen.</li>
  <li>Bei der Verdauung wird Eiweiß in kleine Eiweißbausteine zerlegt. Daraus baut der Körper sein eigenes Eiweiß.</li>
  <li>Besonders gut ist eine Mischung, zum Beispiel Kartoffeln mit Ei oder Brot mit Käse.</li>
  <li>Auch wer kein Fleisch isst, kann genug Eiweiß bekommen, zum Beispiel aus Linsen, Bohnen und Milchprodukten.</li>
</ul>

<div class="wusstest"><strong>Wusstest du?</strong>
<p>Haare und Fingernägel bestehen fast nur aus Eiweiß. Sie wachsen jeden Tag ein kleines Stück.</p></div>

<div class="merke"><strong>Das Wichtigste</strong>
<p>Eiweiße (Proteine) sind vor allem Baustoffe. Der Körper braucht sie zum Wachsen und für Muskeln, Haut und Haare. Es gibt tierisches und pflanzliches Eiweiß.</p></div>

<div class="wusstest"><strong>Ideen für deine Präsentation</strong>
<p>Stelle tierische und pflanzliche Eiweißlieferanten in zwei Spalten gegenüber. Zeige einen Teller mit einer guten Mischung, zum Beispiel Pellkartoffeln mit Quark.</p></div>
"""
},
{
"slug": "ballaststoffe",
"titel": "Ballaststoffe",
"kurz": "Pflanzenfasern, die satt machen und den Darm in Schwung halten",
"symbol": apfel(32, 34, 0.75),
"inhalt": """
<p class="lead">Ballaststoffe kann dein Körper nicht verdauen. Trotzdem sind sie sehr wichtig für einen gesunden Darm.</p>

<h2>Was sind Ballaststoffe?</h2>
<p>Ballaststoffe sind <strong>Fasern aus Pflanzen</strong>. Sie liefern fast keine Energie. Früher dachte man, sie sind nur unnützer „Ballast“. Daher kommt der Name.</p>

<h2>Wo stecken sie drin?</h2>
<ul>
  <li>Vollkornbrot, Haferflocken, Naturreis</li>
  <li>Gemüse und Obst, besonders mit Schale</li>
  <li>Bohnen, Linsen, Erbsen und Nüsse</li>
  <li>In Fleisch, Fisch, Milch und Eiern sind <strong>keine</strong> Ballaststoffe.</li>
</ul>

<h2>Wozu braucht der Körper sie?</h2>
<ul>
  <li>Ballaststoffe nehmen im Darm Wasser auf und <strong>quellen auf</strong>. Deshalb machen sie <strong>lange satt</strong>.</li>
  <li>Sie bringen den <strong>Darm in Schwung</strong>. Der Nahrungsbrei wird gut weitertransportiert. So bekommt man keine Verstopfung.</li>
  <li>Sie sind Futter für nützliche <strong>Bakterien</strong> im Dickdarm.</li>
</ul>

<h2>Gut zu wissen</h2>
<ul>
  <li>Wer viele Ballaststoffe isst, muss auch <strong>viel trinken</strong>. Sonst können sie nicht aufquellen.</li>
  <li>Weißbrot und Toast enthalten viel weniger Ballaststoffe als Vollkornbrot.</li>
</ul>

<div class="wusstest"><strong>Wusstest du?</strong>
<p>Gibst du Haferflocken in Wasser, werden sie nach einiger Zeit dick und weich. Genauso quellen Ballaststoffe in deinem Darm auf.</p></div>

<div class="merke"><strong>Das Wichtigste</strong>
<p>Ballaststoffe sind Pflanzenfasern. Der Körper kann sie nicht verdauen. Sie machen lange satt und halten den Darm gesund. Dazu muss man genug trinken.</p></div>

<div class="wusstest"><strong>Ideen für deine Präsentation</strong>
<p>Mache den Quell-Versuch mit Haferflocken und Wasser vor. Vergleiche ein Vollkornbrot mit einem Toastbrot.</p></div>
"""
},
{
"slug": "mineralstoffe",
"titel": "Mineralstoffe",
"kurz": "Calcium, Eisen und Co. für Knochen, Zähne und Blut",
"symbol": milch(32, 34, 0.62),
"inhalt": """
<p class="lead">Mineralstoffe liefern keine Energie. Der Körper braucht sie aber für Knochen, Zähne, Blut und Muskeln.</p>

<h2>Was sind Mineralstoffe?</h2>
<p>Mineralstoffe kommen ursprünglich aus dem <strong>Boden und aus Gestein</strong>. Pflanzen nehmen sie mit dem Wasser auf. Wir bekommen sie, wenn wir Pflanzen oder Tiere essen oder Mineralwasser trinken. Der Körper kann sie nicht selbst herstellen.</p>

<h2>Wichtige Mineralstoffe</h2>
<div class="tabelle-scroll"><table>
  <thead><tr><th>Mineralstoff</th><th>Wozu?</th><th>Wo steckt er drin?</th></tr></thead>
  <tbody>
    <tr><th>Calcium</th><td>feste Knochen und Zähne</td><td>Milch, Käse, Joghurt, Brokkoli, Mineralwasser</td></tr>
    <tr><th>Eisen</th><td>für das Blut: Es transportiert den Sauerstoff.</td><td>Fleisch, Linsen, Haferflocken, Vollkorn</td></tr>
    <tr><th>Iod</th><td>für die Schilddrüse, für Wachstum</td><td>Seefisch, Iodsalz</td></tr>
    <tr><th>Magnesium</th><td>für die Muskeln und Nerven</td><td>Nüsse, Vollkorn, Bananen</td></tr>
  </tbody>
</table></div>

<h2>Gut zu wissen</h2>
<ul>
  <li>Bei <strong>Eisenmangel</strong> ist man oft müde und blass.</li>
  <li>Bei <strong>Calciummangel</strong> werden die Knochen nicht richtig fest.</li>
  <li>Auch <strong>Kochsalz</strong> ist ein Mineralstoff. Davon essen viele Menschen aber zu viel, zum Beispiel in Chips, Wurst und Fertiggerichten.</li>
</ul>

<div class="wusstest"><strong>Wusstest du?</strong>
<p>Im Körper eines Erwachsenen steckt etwa ein Kilogramm Calcium. Fast alles davon ist in den Knochen und Zähnen.</p></div>

<div class="merke"><strong>Das Wichtigste</strong>
<p>Mineralstoffe wie Calcium, Eisen, Iod und Magnesium liefern keine Energie, sind aber lebenswichtig. Der Körper kann sie nicht selbst herstellen. Er bekommt sie aus der Nahrung und aus dem Wasser.</p></div>

<div class="wusstest"><strong>Ideen für deine Präsentation</strong>
<p>Zeige zu jedem Mineralstoff ein Körperteil und passende Lebensmittel. Schaut euch das Etikett einer Mineralwasserflasche an: Dort stehen die Mineralstoffe drauf.</p></div>
"""
},
{
"slug": "vitamine",
"titel": "Vitamine",
"kurz": "Kleine Mengen mit großer Wirkung, vor allem aus Obst und Gemüse",
"symbol": moehre(32, 34, 0.75),
"inhalt": """
<p class="lead">Vitamine braucht der Körper nur in sehr kleinen Mengen. Aber er braucht sie regelmäßig, sonst wird er krank.</p>

<h2>Was sind Vitamine?</h2>
<p>Vitamine liefern keine Energie. Sie helfen dem Körper aber bei vielen Aufgaben. Es gibt 13 Vitamine. Sie haben <strong>Buchstaben</strong> als Namen, zum Beispiel A, C oder D. Fast alle muss der Körper mit der Nahrung aufnehmen.</p>

<h2>Wichtige Vitamine</h2>
<div class="tabelle-scroll"><table>
  <thead><tr><th>Vitamin</th><th>Wozu?</th><th>Wo steckt es drin?</th></tr></thead>
  <tbody>
    <tr><th>Vitamin A</th><td>gutes Sehen, besonders im Dunkeln</td><td>Möhren, Spinat, Paprika, Milch</td></tr>
    <tr><th>B-Vitamine</th><td>für Nerven und für die Energie im Körper</td><td>Vollkorn, Milch, Fleisch, Eier</td></tr>
    <tr><th>Vitamin C</th><td>hilft bei der Abwehr von Krankheiten</td><td>Paprika, Kiwi, Orangen, Brokkoli</td></tr>
    <tr><th>Vitamin D</th><td>feste Knochen und Zähne</td><td>Seefisch, Eier; die Haut bildet es mit Sonnenlicht</td></tr>
  </tbody>
</table></div>

<h2>Gut zu wissen</h2>
<ul>
  <li>Viele Vitamine sind <strong>empfindlich</strong>. Hitze, Licht und Luft zerstören sie. Obst und Gemüse also am besten frisch essen oder nur kurz kochen.</li>
  <li>Fehlt ein Vitamin lange, wird man krank.</li>
  <li>Wer jeden Tag viel Obst und Gemüse isst, bekommt meistens genug Vitamine.</li>
</ul>

<div class="wusstest"><strong>Wusstest du?</strong>
<p>Früher waren Seefahrer oft monatelang auf dem Meer, ohne frisches Obst und Gemüse. Viele bekamen die Krankheit Skorbut: Das Zahnfleisch blutete und Wunden heilten nicht. Der Grund war Mangel an Vitamin C. Und: Eine rote Paprika enthält mehr Vitamin C als eine Zitrone.</p></div>

<div class="merke"><strong>Das Wichtigste</strong>
<p>Vitamine liefern keine Energie, sind aber lebenswichtig. Der Körper braucht sie nur in kleinen Mengen, aber regelmäßig. Viele Vitamine stecken in frischem Obst und Gemüse.</p></div>

<div class="wusstest"><strong>Ideen für deine Präsentation</strong>
<p>Stelle zu jedem Vitamin einen „Vitamin-Steckbrief“ mit Lebensmittel und Aufgabe vor. Erzähle die Geschichte der Seefahrer und des Skorbuts.</p></div>
"""
},
{
"slug": "wasser",
"titel": "Wasser",
"kurz": "Der Körper besteht zu mehr als der Hälfte aus Wasser",
"symbol": glas(32, 34, 0.9),
"inhalt": """
<p class="lead">Ohne Essen kann ein Mensch einige Wochen überleben. Ohne Wasser schafft er nur wenige Tage. Wasser ist lebenswichtig.</p>

<h2>Wasser im Körper</h2>
<p>Dein Körper besteht zu <strong>mehr als der Hälfte aus Wasser</strong>. Wasser liefert keine Energie. Aber ohne Wasser funktioniert im Körper nichts.</p>

<h2>Wozu braucht der Körper Wasser?</h2>
<ul>
  <li><strong>Transport</strong>: Das Blut besteht zum großen Teil aus Wasser. Es bringt Nährstoffe und Sauerstoff zu allen Zellen.</li>
  <li><strong>Kühlen</strong>: Wenn dir heiß ist, schwitzt du. Der Schweiß verdunstet auf der Haut und kühlt dich.</li>
  <li><strong>Verdauung</strong>: Speichel und Verdauungssäfte bestehen fast nur aus Wasser.</li>
  <li><strong>Ausscheiden</strong>: Mit dem Urin werden Abfallstoffe aus dem Körper gespült.</li>
</ul>

<h2>Wie viel solltest du trinken?</h2>
<ul>
  <li>Du verlierst jeden Tag Wasser: durch Schwitzen, beim Atmen und auf der Toilette.</li>
  <li>Kinder in deinem Alter sollten etwa <strong>1 bis 1,5 Liter</strong> am Tag trinken. Bei Hitze oder Sport mehr.</li>
  <li>Am besten sind <strong>Wasser</strong>, Mineralwasser und ungesüßter Tee. Limonade und Saft enthalten viel Zucker.</li>
  <li>Trinkst du zu wenig, bekommst du Kopfschmerzen, wirst müde und kannst dich schlecht konzentrieren.</li>
</ul>

<div class="wusstest"><strong>Wusstest du?</strong>
<p>Auch Lebensmittel enthalten Wasser. Eine Gurke und eine Wassermelone bestehen zu über 90 Prozent aus Wasser.</p></div>

<div class="merke"><strong>Das Wichtigste</strong>
<p>Wasser liefert keine Energie, ist aber lebenswichtig. Es transportiert Stoffe, kühlt den Körper und hilft bei der Verdauung. Trinke jeden Tag genug, am besten Wasser.</p></div>

<div class="wusstest"><strong>Ideen für deine Präsentation</strong>
<p>Zeige mit Wasserflaschen, wie viel du am Tag trinken solltest. Vergleiche, wie viele Zuckerwürfel in einem Glas Limonade stecken und wie viele in einem Glas Wasser.</p></div>
"""
},
]

for _it in INFOTEXTE:
    Z.SYMBOLE[_it["slug"]] = _it["symbol"]
