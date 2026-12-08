"""Reihe 3: Infotexte zu den Nährstoffgruppen (Grundlage für Präsentationen).

Jeder Infotext hat zwei Fassungen:
  ausfuehrlich – anspruchsvollerer Fließtext mit Fachbegriffen
  einfach      – einfache Sprache in Stichpunkten
Auf der Seite kann man zwischen beiden umschalten.
"""
import zeichnungen as Z
from zeichnungen import apfel
from zeichnungen3 import brot, butter, ei, moehre, glas, milch

INFOTEXTE = [
# ------------------------------------------------------------------ Kohlenhydrate
{
"slug": "kohlenhydrate",
"titel": "Kohlenhydrate",
"kurz": "Zucker und Stärke: der wichtigste Energielieferant",
"symbol": brot(32, 34, 0.75),
"ausfuehrlich": """
<p class="lead">Kohlenhydrate sind der wichtigste Energielieferant des Menschen. Mehr als die Hälfte der Energie, die wir täglich brauchen, sollte aus ihnen stammen.</p>

<h2>Woher kommen Kohlenhydrate?</h2>
<p>Alle Kohlenhydrate stammen ursprünglich von Pflanzen. Grüne Pflanzen stellen bei der <span class="fachwort">Fotosynthese</span> mithilfe von Sonnenlicht aus Kohlenstoffdioxid und Wasser <strong>Traubenzucker</strong> her (Fachwort: <span class="fachwort">Glucose</span>). Einen Teil davon wandeln sie in <strong>Stärke</strong> um und speichern ihn, zum Beispiel in Kartoffelknollen oder in Getreidekörnern. Wenn wir Brot, Nudeln oder Kartoffeln essen, nutzen wir also die Energievorräte der Pflanzen.</p>

<h2>Einfachzucker, Zweifachzucker, Vielfachzucker</h2>
<p>Kohlenhydrate bestehen aus Zuckerbausteinen. Man unterscheidet sie danach, wie viele Bausteine miteinander verbunden sind:</p>
<div class="tabelle-scroll"><table>
  <thead><tr><th>Gruppe</th><th>Aufbau</th><th>Beispiele</th></tr></thead>
  <tbody>
    <tr><th>Einfachzucker</th><td>ein Baustein</td><td>Traubenzucker (Glucose), Fruchtzucker</td></tr>
    <tr><th>Zweifachzucker</th><td>zwei Bausteine</td><td>Haushaltszucker, Milchzucker</td></tr>
    <tr><th>Vielfachzucker</th><td>sehr viele Bausteine, wie eine lange Perlenkette</td><td>Stärke in Getreide und Kartoffeln</td></tr>
  </tbody>
</table></div>

<h2>Was passiert im Körper?</h2>
<p>Die Verdauung der Stärke beginnt schon im Mund: Ein Stoff im Speichel spaltet die lange Kette in kleinere Stücke. Im Dünndarm wird sie vollständig in Traubenzucker zerlegt. Dieser gelangt ins Blut und wird zu allen Zellen transportiert. Dort wird er zur Energiegewinnung genutzt, zum Beispiel für die Muskeln. Das <strong>Gehirn</strong> ist besonders auf Traubenzucker angewiesen: Es verbraucht etwa ein Fünftel der Energie des ganzen Körpers.</p>
<p>Einen kleinen Vorrat legt der Körper in Leber und Muskeln an. Nimmt man aber dauerhaft mehr Kohlenhydrate auf, als man verbraucht, wandelt der Körper sie in <strong>Fett</strong> um.</p>

<h2>Schnelle und langsame Energie</h2>
<p>Zucker aus Süßigkeiten oder Limonade gelangt sehr schnell ins Blut. Der <span class="fachwort">Blutzuckerspiegel</span> steigt stark an, fällt aber auch schnell wieder ab. Danach fühlt man sich oft müde und bekommt erneut Hunger. Stärke aus <strong>Vollkornprodukten</strong> muss erst Baustein für Baustein zerlegt werden. Der Zucker gelangt langsam und gleichmäßig ins Blut. So bleibt man länger satt und leistungsfähig. Zu viel Zucker begünstigt außerdem <strong>Karies</strong>, weil Bakterien im Mund den Zucker zu Säuren umbauen, die den Zahnschmelz angreifen.</p>
""",
"einfach": """
<p class="lead">Kohlenhydrate geben dir Energie.</p>
<h2>Was ist das?</h2>
<ul>
  <li>Es gibt Zucker und Stärke.</li>
  <li>Zucker schmeckt süß, zum Beispiel Traubenzucker.</li>
  <li>Stärke besteht aus vielen Zuckerbausteinen, wie eine lange Perlenkette.</li>
  <li>Pflanzen stellen Kohlenhydrate mithilfe von Sonnenlicht her.</li>
</ul>
<h2>Wo steckt es drin?</h2>
<ul>
  <li>Stärke: Brot, Nudeln, Reis, Kartoffeln, Haferflocken</li>
  <li>Zucker: Obst, Honig, Süßigkeiten, Limonade</li>
</ul>
<h2>Wofür ist es wichtig?</h2>
<ul>
  <li>Es ist der wichtigste <strong>Energielieferant</strong>.</li>
  <li>Muskeln brauchen die Energie zum Bewegen.</li>
  <li>Das <strong>Gehirn</strong> braucht Traubenzucker zum Denken.</li>
</ul>
<h2>Gut zu wissen</h2>
<ul>
  <li>Zucker gibt schnell Energie. Die Energie ist aber auch schnell weg.</li>
  <li><strong>Vollkorn</strong> gibt langsam Energie. Du bleibst lange satt.</li>
  <li>Zu viel Zucker macht die Zähne kaputt (Karies).</li>
  <li>Zu viel Zucker kann dick machen.</li>
</ul>
""",
"wusstest": "Kaust du ein Stück Brot lange, schmeckt es plötzlich süß. Der Speichel zerlegt die Stärke schon im Mund in Zucker.",
"merke": "Kohlenhydrate (Zucker und Stärke) sind der wichtigste Energielieferant. Vollkornprodukte sind besonders gut, weil sie lange satt machen.",
"ideen": "Zeige Fotos von Lebensmitteln mit Stärke und mit Zucker. Führe den Stärkenachweis mit Iod-Lösung vor: Die Kartoffel färbt sich blau-schwarz.",
},
# ------------------------------------------------------------------ Fette
{
"slug": "fette",
"titel": "Fette",
"kurz": "Viel Energie, Energiespeicher und Wärmeschutz",
"symbol": butter(32, 36, 0.8),
"ausfuehrlich": """
<p class="lead">Fette sind die energiereichsten Nährstoffe. Ein Gramm Fett liefert etwa 37 Kilojoule, mehr als doppelt so viel wie ein Gramm Kohlenhydrate oder Eiweiß (etwa 17 Kilojoule).</p>

<h2>Sichtbare und versteckte Fette</h2>
<p>Fette stammen von Tieren und von Pflanzen. <strong>Sichtbare Fette</strong> erkennt man sofort, zum Beispiel Butter, Margarine oder Öl. Viel häufiger nehmen wir aber <strong>versteckte Fette</strong> auf. Sie stecken in Wurst, Käse, Chips, Pommes, Schokolade, Kuchen und Fertiggerichten. Wer viele solcher Lebensmittel isst, nimmt oft unbemerkt sehr viel Fett zu sich.</p>

<h2>Aufgaben im Körper</h2>
<ul>
  <li><strong>Energielieferant und Energiespeicher:</strong> Was der Körper nicht sofort braucht, speichert er als Fettgewebe. Fett ist ein sehr platzsparender Speicher.</li>
  <li><strong>Wärmeschutz:</strong> Das Fett unter der Haut schützt vor Auskühlung, ähnlich wie eine Jacke.</li>
  <li><strong>Polster:</strong> Fett umhüllt Organe wie die Nieren und schützt sie vor Stößen.</li>
  <li><strong>Baustoff:</strong> Fettähnliche Stoffe sind ein Teil der Hülle jeder Körperzelle.</li>
  <li><strong>Träger von Vitaminen:</strong> Die Vitamine A, D, E und K lösen sich nur in Fett. Ohne Fett kann der Körper sie nicht aufnehmen.</li>
</ul>

<h2>Fett ist nicht gleich Fett</h2>
<p>Tierische Fette wie Butter oder Schmalz sind bei Zimmertemperatur meist <strong>fest</strong>. Pflanzliche Fette wie Raps-, Oliven- oder Sonnenblumenöl sind meist <strong>flüssig</strong>. Pflanzliche Öle, Nüsse und Seefisch enthalten besonders wertvolle Fettbausteine. Einige davon kann der Körper nicht selbst herstellen. Er muss sie mit der Nahrung aufnehmen. Man nennt sie deshalb <span class="fachwort">lebensnotwendige (essenzielle) Fettsäuren</span>. Ernährungsfachleute empfehlen daher vor allem Rapsöl, Walnüsse und ab und zu fetten Seefisch wie Lachs.</p>

<h2>Verdauung und zu viel Fett</h2>
<p>Fett löst sich nicht in Wasser. Im Dünndarm zerteilt die <strong>Galle</strong> das Fett deshalb in winzige Tröpfchen, ähnlich wie Spülmittel das Fett im Abwaschwasser. Der Saft der Bauchspeicheldrüse zerlegt die Tröpfchen dann in Fettbausteine. Wer dauerhaft zu viel Fett isst, nimmt mehr Energie auf, als er verbraucht. Die Folge ist <strong>Übergewicht</strong>. Auf lange Sicht steigt dadurch das Risiko für Erkrankungen von Herz und Blutgefäßen.</p>
""",
"einfach": """
<p class="lead">Fette haben sehr viel Energie.</p>
<h2>Was ist das?</h2>
<ul>
  <li>Fette sind Nährstoffe mit der <strong>meisten Energie</strong>.</li>
  <li>Sie haben mehr als doppelt so viel Energie wie Kohlenhydrate.</li>
  <li>Es gibt tierische Fette (zum Beispiel Butter) und pflanzliche Fette (zum Beispiel Öl).</li>
</ul>
<h2>Wo steckt es drin?</h2>
<ul>
  <li>Sichtbar: Butter, Margarine, Öl</li>
  <li>Versteckt: Käse, Wurst, Nüsse, Chips, Pommes, Schokolade, Kuchen</li>
</ul>
<h2>Wofür ist es wichtig?</h2>
<ul>
  <li>Fett gibt viel <strong>Energie</strong>.</li>
  <li>Fett ist ein <strong>Energiespeicher</strong> (Fettpolster).</li>
  <li>Fett unter der Haut schützt vor <strong>Kälte</strong>.</li>
  <li>Fett <strong>polstert</strong> Organe, zum Beispiel die Nieren.</li>
  <li>Die Vitamine A, D, E und K braucht Fett, damit der Körper sie aufnehmen kann.</li>
</ul>
<h2>Gut zu wissen</h2>
<ul>
  <li>Pflanzliche Öle, zum Beispiel <strong>Rapsöl</strong>, und Nüsse sind besonders gesund.</li>
  <li>In Chips, Pommes und Wurst ist viel verstecktes Fett.</li>
  <li>Zu viel Fett macht dick (<strong>Übergewicht</strong>).</li>
</ul>
""",
"wusstest": "Ein Gramm Fett liefert etwa 37 Kilojoule. Ein Gramm Zucker liefert nur etwa 17 Kilojoule. In einer großen Tüte Chips stecken oft über 50 Gramm Fett.",
"merke": "Fette liefern besonders viel Energie, speichern Energie und schützen vor Kälte. Gesund sind vor allem pflanzliche Öle und Nüsse. Zu viel Fett führt zu Übergewicht.",
"ideen": "Führe die Fettfleckprobe vor: Reibe Chips oder Nüsse auf Papier. Es bleibt ein durchscheinender Fleck. Vergleiche auf Verpackungen, wie viel Fett in verschiedenen Snacks steckt.",
},
# ------------------------------------------------------------------ Eiweiße
{
"slug": "eiweisse",
"titel": "Eiweiße",
"kurz": "Der wichtigste Baustoff für Muskeln, Haut und Haare",
"symbol": ei(32, 34, 0.8),
"ausfuehrlich": """
<p class="lead">Eiweiße, Fachwort <span class="fachwort">Proteine</span>, sind die wichtigsten Baustoffe des Körpers. Das Wort Protein kommt aus dem Griechischen und bedeutet so viel wie „das Erste“ oder „das Wichtigste“.</p>

<h2>Aufbau: Bausteine wie Buchstaben</h2>
<p>Eiweiße bestehen aus langen Ketten von <strong>Eiweißbausteinen</strong> (Fachwort: <span class="fachwort">Aminosäuren</span>). Es gibt 20 verschiedene davon. So wie man aus 26 Buchstaben unzählige Wörter bilden kann, kann der Körper aus den 20 Bausteinen tausende verschiedene Eiweiße bauen. Bei der Verdauung werden die Eiweiße aus der Nahrung zuerst im <strong>Magen</strong> und dann im <strong>Dünndarm</strong> in ihre Bausteine zerlegt. Aus diesen baut der Körper anschließend seine eigenen Eiweiße zusammen.</p>
<p>Einige Bausteine kann der Körper nicht selbst herstellen. Sie müssen mit der Nahrung aufgenommen werden. Man nennt sie <span class="fachwort">lebensnotwendige (essenzielle) Aminosäuren</span>.</p>

<h2>Aufgaben im Körper</h2>
<ul>
  <li><strong>Baustoff:</strong> Muskeln, Haut, Haare und Fingernägel bestehen zum großen Teil aus Eiweiß.</li>
  <li><strong>Wachstum und Reparatur:</strong> Für neue Zellen und für die Heilung von Wunden wird Eiweiß gebraucht.</li>
  <li><strong>Verdauung:</strong> Die Stoffe in den Verdauungssäften, die die Nahrung zerlegen, sind Eiweiße.</li>
  <li><strong>Abwehr:</strong> Abwehrstoffe gegen Krankheitserreger (Antikörper) sind Eiweiße.</li>
  <li><strong>Transport:</strong> Der rote Blutfarbstoff, der den Sauerstoff transportiert, ist ein Eiweiß.</li>
</ul>
<p>Eiweiße können auch Energie liefern. Der Körper nutzt sie aber vor allem zum Bauen. Anders als Fett kann er Eiweiß kaum speichern. Deshalb muss man <strong>jeden Tag</strong> genug davon essen. Kinder und Jugendliche brauchen knapp ein Gramm Eiweiß pro Kilogramm Körpergewicht am Tag, weil sie noch wachsen.</p>

<h2>Tierisches und pflanzliches Eiweiß</h2>
<p>Eiweiß steckt in tierischen Lebensmitteln wie Fleisch, Fisch, Eiern, Milch und Käse und in pflanzlichen Lebensmitteln wie Bohnen, Linsen, Erbsen, Nüssen, Vollkorn und Tofu. Tierisches Eiweiß ähnelt dem Eiweiß des Menschen stärker. Der Körper kann es deshalb meist besser verwerten. Man sagt, es hat eine hohe <span class="fachwort">biologische Wertigkeit</span>.</p>
<p>Besonders hoch ist die Wertigkeit, wenn man verschiedene Eiweißquellen <strong>kombiniert</strong>, denn sie ergänzen sich in ihren Bausteinen. Gute Kombinationen sind Kartoffeln mit Ei, Kartoffeln mit Quark, Brot mit Käse oder Bohnen mit Mais. So können auch Menschen, die kein Fleisch essen, ihren Bedarf gut decken.</p>
""",
"einfach": """
<p class="lead">Eiweiße sind die Baustoffe deines Körpers.</p>
<h2>Was ist das?</h2>
<ul>
  <li>Das Fachwort für Eiweiße ist <strong>Proteine</strong>.</li>
  <li>Eiweiße bestehen aus vielen kleinen Eiweißbausteinen.</li>
  <li>Der Körper zerlegt das Eiweiß aus der Nahrung in diese Bausteine.</li>
  <li>Daraus baut er sein eigenes Eiweiß.</li>
</ul>
<h2>Wo steckt es drin?</h2>
<ul>
  <li>Tierisch: Fleisch, Fisch, Eier, Milch, Joghurt, Käse</li>
  <li>Pflanzlich: Bohnen, Linsen, Erbsen, Nüsse, Vollkorn, Tofu</li>
</ul>
<h2>Wofür ist es wichtig?</h2>
<ul>
  <li>Eiweiß ist ein <strong>Baustoff</strong> für Muskeln, Haut, Haare und Fingernägel.</li>
  <li>Der Körper braucht es zum <strong>Wachsen</strong>.</li>
  <li>Wunden heilen mit Eiweiß.</li>
  <li>Auch Abwehrstoffe gegen Krankheiten bestehen aus Eiweiß.</li>
</ul>
<h2>Gut zu wissen</h2>
<ul>
  <li>Kinder brauchen viel Eiweiß, weil sie wachsen.</li>
  <li>Der Körper kann Eiweiß kaum speichern. Man braucht es jeden Tag.</li>
  <li>Eine Mischung ist besonders gut, zum Beispiel Kartoffeln mit Ei.</li>
  <li>Auch ohne Fleisch bekommt man genug Eiweiß, zum Beispiel aus Linsen und Milch.</li>
</ul>
""",
"wusstest": "Haare und Fingernägel bestehen fast nur aus Eiweiß. Ein Haar wächst etwa einen Zentimeter im Monat.",
"merke": "Eiweiße (Proteine) sind vor allem Baustoffe. Der Körper braucht sie zum Wachsen und für Muskeln, Haut und Haare. Eine Mischung aus tierischem und pflanzlichem Eiweiß ist besonders wertvoll.",
"ideen": "Stelle tierische und pflanzliche Eiweißlieferanten in zwei Spalten gegenüber. Zeige einen Teller mit einer guten Mischung, zum Beispiel Pellkartoffeln mit Quark.",
},
# ------------------------------------------------------------------ Ballaststoffe
{
"slug": "ballaststoffe",
"titel": "Ballaststoffe",
"kurz": "Pflanzenfasern, die satt machen und den Darm in Schwung halten",
"symbol": apfel(32, 34, 0.75),
"ausfuehrlich": """
<p class="lead">Ballaststoffe sind Bestandteile der Nahrung, die unser Körper nicht verdauen kann. Früher hielt man sie für unnützen „Ballast“. Heute weiß man: Für einen gesunden Darm sind sie unverzichtbar.</p>

<h2>Was sind Ballaststoffe?</h2>
<p>Ballaststoffe sind <strong>Pflanzenfasern</strong>. Ein großer Teil davon stammt aus den Zellwänden der Pflanzenzellen. Unsere Verdauungssäfte können diese Fasern nicht in Bausteine zerlegen. Deshalb gelangen sie nicht ins Blut, sondern wandern durch den ganzen Darm. Sie liefern daher kaum Energie. In tierischen Lebensmitteln wie Fleisch, Fisch, Milch und Eiern sind <strong>keine</strong> Ballaststoffe enthalten.</p>
<p>Besonders viele Ballaststoffe stecken in Vollkornprodukten, Haferflocken, Hülsenfrüchten wie Linsen und Bohnen, in Gemüse, Obst und Nüssen. Bei Weißmehl werden die äußeren Schichten des Getreidekorns entfernt. Darin sitzen aber die meisten Ballaststoffe. Deshalb enthält Weißbrot viel weniger davon als Vollkornbrot.</p>

<h2>Wie wirken Ballaststoffe?</h2>
<ul>
  <li><strong>Sie quellen auf:</strong> Ballaststoffe binden im Darm Wasser und vergrößern so ihr Volumen. Magen und Darm sind länger gefüllt. Man bleibt lange <strong>satt</strong>.</li>
  <li><strong>Sie halten den Darm in Schwung:</strong> Der größere Nahrungsbrei dehnt die Darmwand. Das regt die Darmmuskeln an, den Brei weiterzuschieben. So wird <strong>Verstopfung</strong> verhindert.</li>
  <li><strong>Sie bremsen den Zucker:</strong> Ballaststoffe sorgen dafür, dass Zucker langsamer ins Blut gelangt. Der Blutzuckerspiegel steigt gleichmäßiger an.</li>
  <li><strong>Sie füttern die Darmbakterien:</strong> Im Dickdarm leben Billionen nützlicher Bakterien. Sie ernähren sich von Ballaststoffen und tragen zu einem gesunden Darm bei.</li>
</ul>

<h2>Genug Ballaststoffe – und genug trinken</h2>
<p>Erwachsene sollten etwa 30 Gramm Ballaststoffe am Tag essen. Die meisten Menschen in Deutschland essen deutlich weniger. Wichtig ist: Ballaststoffe können nur aufquellen, wenn genug Flüssigkeit vorhanden ist. Wer viele Ballaststoffe isst, muss deshalb auch <strong>viel trinken</strong>. Sonst kann es sogar zu Verstopfung kommen.</p>
""",
"einfach": """
<p class="lead">Ballaststoffe halten deinen Darm gesund.</p>
<h2>Was ist das?</h2>
<ul>
  <li>Ballaststoffe sind <strong>Fasern aus Pflanzen</strong>.</li>
  <li>Der Körper kann sie <strong>nicht verdauen</strong>.</li>
  <li>Sie liefern fast keine Energie.</li>
  <li>Früher dachte man, sie sind nur unnützer „Ballast“. Daher kommt der Name.</li>
</ul>
<h2>Wo steckt es drin?</h2>
<ul>
  <li>Vollkornbrot, Haferflocken, Naturreis</li>
  <li>Gemüse und Obst, besonders mit Schale</li>
  <li>Bohnen, Linsen, Erbsen, Nüsse</li>
  <li>In Fleisch, Fisch, Milch und Eiern sind <strong>keine</strong> Ballaststoffe.</li>
</ul>
<h2>Wofür ist es wichtig?</h2>
<ul>
  <li>Ballaststoffe <strong>quellen</strong> im Darm auf.</li>
  <li>Sie machen <strong>lange satt</strong>.</li>
  <li>Sie bringen den <strong>Darm in Schwung</strong>. Man bekommt keine Verstopfung.</li>
  <li>Sie sind Futter für nützliche Bakterien im Darm.</li>
</ul>
<h2>Gut zu wissen</h2>
<ul>
  <li>Wer viele Ballaststoffe isst, muss <strong>viel trinken</strong>.</li>
  <li>Weißbrot hat viel weniger Ballaststoffe als Vollkornbrot.</li>
</ul>
""",
"wusstest": "Gibst du Haferflocken in Wasser, werden sie nach einiger Zeit dick und weich. Genauso quellen Ballaststoffe in deinem Darm auf.",
"merke": "Ballaststoffe sind Pflanzenfasern, die der Körper nicht verdauen kann. Sie machen lange satt und halten den Darm gesund. Dazu muss man genug trinken.",
"ideen": "Führe den Quell-Versuch mit Haferflocken und Wasser vor. Vergleiche ein Vollkornbrot mit einem Toastbrot.",
},
# ------------------------------------------------------------------ Mineralstoffe
{
"slug": "mineralstoffe",
"titel": "Mineralstoffe",
"kurz": "Calcium, Eisen und Co. für Knochen, Zähne und Blut",
"symbol": milch(32, 34, 0.62),
"ausfuehrlich": """
<p class="lead">Mineralstoffe liefern keine Energie. Trotzdem sind sie lebenswichtig: Sie sind Baustoffe für Knochen und Zähne und sorgen dafür, dass Blut, Muskeln und Nerven funktionieren.</p>

<h2>Woher kommen Mineralstoffe?</h2>
<p>Mineralstoffe stammen ursprünglich aus dem <strong>Boden und aus Gestein</strong>. Regenwasser löst sie heraus. Pflanzen nehmen sie mit dem Wasser über die Wurzeln auf. Wir bekommen sie, wenn wir Pflanzen essen, Tiere, die Pflanzen gefressen haben, oder wenn wir Mineralwasser trinken. Der Körper kann Mineralstoffe <strong>nicht selbst herstellen</strong>. Außerdem verliert er ständig welche, zum Beispiel mit dem Schweiß und dem Urin.</p>

<h2>Mengenelemente und Spurenelemente</h2>
<p>Von manchen Mineralstoffen braucht der Körper relativ viel, man nennt sie <span class="fachwort">Mengenelemente</span>. Von anderen braucht er nur winzige Mengen, sie heißen <span class="fachwort">Spurenelemente</span>.</p>
<div class="tabelle-scroll"><table>
  <thead><tr><th>Mineralstoff</th><th>Aufgabe im Körper</th><th>enthalten in</th></tr></thead>
  <tbody>
    <tr><th>Calcium<br><small>Mengenelement</small></th><td>Baustoff für Knochen und Zähne, wichtig für Muskeln und Nerven</td><td>Milch, Käse, Joghurt, Brokkoli, Grünkohl, Mineralwasser</td></tr>
    <tr><th>Magnesium<br><small>Mengenelement</small></th><td>für Muskeln und Nerven</td><td>Nüsse, Vollkorn, Haferflocken, Bananen</td></tr>
    <tr><th>Natrium<br><small>Mengenelement</small></th><td>regelt den Wasserhaushalt; steckt im Kochsalz</td><td>Salz, Wurst, Käse, Brot, Chips</td></tr>
    <tr><th>Eisen<br><small>Spurenelement</small></th><td>Teil des roten Blutfarbstoffs, der Sauerstoff transportiert</td><td>Fleisch, Linsen, Haferflocken, Vollkorn</td></tr>
    <tr><th>Iod<br><small>Spurenelement</small></th><td>für die Schilddrüse; sie steuert Wachstum und Entwicklung</td><td>Seefisch, Iodsalz</td></tr>
    <tr><th>Fluorid<br><small>Spurenelement</small></th><td>härtet den Zahnschmelz</td><td>Zahnpasta, Fluoridsalz, schwarzer Tee</td></tr>
  </tbody>
</table></div>

<h2>Mangel und Überschuss</h2>
<p>Bis zum Alter von etwa 30 Jahren baut der Körper Knochenmasse auf. Wer als Kind und Jugendlicher genug <strong>Calcium</strong> aufnimmt, hat stabilere Knochen bis ins Alter. Fehlt <strong>Eisen</strong>, kann das Blut weniger Sauerstoff transportieren. Man ist müde, blass und weniger leistungsfähig. Eisen aus Pflanzen nimmt der Körper besser auf, wenn man gleichzeitig Vitamin C zu sich nimmt, zum Beispiel ein Glas Orangensaft zum Haferflockenmüsli. Weil die Böden in Deutschland wenig <strong>Iod</strong> enthalten, verwendet man Iodsalz.</p>
<p>Von einem Mineralstoff essen viele Menschen allerdings zu viel: <strong>Kochsalz</strong>. Es steckt vor allem versteckt in Brot, Wurst, Käse, Chips und Fertiggerichten. Zu viel Salz kann auf Dauer den Blutdruck erhöhen.</p>
""",
"einfach": """
<p class="lead">Mineralstoffe braucht der Körper für Knochen, Zähne und Blut.</p>
<h2>Was ist das?</h2>
<ul>
  <li>Mineralstoffe kommen aus dem <strong>Boden und aus Gestein</strong>.</li>
  <li>Pflanzen nehmen sie mit dem Wasser auf.</li>
  <li>Der Körper kann sie <strong>nicht selbst herstellen</strong>.</li>
  <li>Mineralstoffe liefern keine Energie.</li>
</ul>
<h2>Wichtige Mineralstoffe</h2>
<div class="tabelle-scroll"><table>
  <thead><tr><th>Mineralstoff</th><th>Wofür?</th><th>Wo steckt er drin?</th></tr></thead>
  <tbody>
    <tr><th>Calcium</th><td>feste Knochen und Zähne</td><td>Milch, Käse, Joghurt, Brokkoli, Mineralwasser</td></tr>
    <tr><th>Eisen</th><td>für das Blut; es transportiert Sauerstoff</td><td>Fleisch, Linsen, Haferflocken, Vollkorn</td></tr>
    <tr><th>Iod</th><td>für die Schilddrüse und das Wachstum</td><td>Seefisch, Iodsalz</td></tr>
    <tr><th>Magnesium</th><td>für Muskeln und Nerven</td><td>Nüsse, Vollkorn, Bananen</td></tr>
  </tbody>
</table></div>
<h2>Gut zu wissen</h2>
<ul>
  <li>Bei <strong>Eisenmangel</strong> ist man müde und blass.</li>
  <li>Bei <strong>Calciummangel</strong> werden die Knochen nicht richtig fest.</li>
  <li>Auch <strong>Kochsalz</strong> ist ein Mineralstoff.</li>
  <li>Viele Menschen essen zu viel Salz, zum Beispiel in Chips und Wurst.</li>
</ul>
""",
"wusstest": "Im Körper eines Erwachsenen steckt etwa ein Kilogramm Calcium. Fast alles davon ist in den Knochen und Zähnen.",
"merke": "Mineralstoffe wie Calcium, Eisen, Iod und Magnesium liefern keine Energie, sind aber lebenswichtig. Der Körper kann sie nicht selbst herstellen. Er bekommt sie aus der Nahrung und aus dem Wasser.",
"ideen": "Zeige zu jedem Mineralstoff ein Körperteil und passende Lebensmittel. Schaut euch das Etikett einer Mineralwasserflasche an: Dort stehen die Mineralstoffe drauf.",
},
# ------------------------------------------------------------------ Vitamine
{
"slug": "vitamine",
"titel": "Vitamine",
"kurz": "Kleine Mengen mit großer Wirkung, vor allem aus Obst und Gemüse",
"symbol": moehre(32, 34, 0.75),
"ausfuehrlich": """
<p class="lead">Vitamine liefern weder Energie noch sind sie Baustoffe. Trotzdem kann der Körper ohne sie nicht richtig arbeiten. Der Name kommt vom lateinischen Wort <em>vita</em> für Leben.</p>

<h2>Was sind Vitamine?</h2>
<p>Vitamine sind Stoffe, die der Körper nur in sehr kleinen Mengen braucht, aber regelmäßig. Er kann sie fast alle <strong>nicht selbst herstellen</strong>. Es gibt 13 Vitamine. Sie werden mit <strong>Buchstaben</strong> bezeichnet. Man teilt sie in zwei Gruppen ein:</p>
<ul>
  <li><span class="fachwort">Fettlösliche Vitamine</span> (A, D, E und K) lösen sich nur in Fett. Der Körper kann sie nur zusammen mit etwas Fett aufnehmen, aber gut speichern.</li>
  <li><span class="fachwort">Wasserlösliche Vitamine</span> (die B-Vitamine und Vitamin C) lösen sich in Wasser. Der Körper kann die meisten davon kaum speichern. Man muss sie deshalb regelmäßig aufnehmen.</li>
</ul>

<h2>Wichtige Vitamine</h2>
<div class="tabelle-scroll"><table>
  <thead><tr><th>Vitamin</th><th>Aufgabe</th><th>enthalten in</th><th>bei Mangel</th></tr></thead>
  <tbody>
    <tr><th>Vitamin A</th><td>Sehen, besonders in der Dämmerung; Haut</td><td>Möhren, Spinat, Paprika (als Vorstufe), Milch, Eier</td><td>schlechtes Sehen im Dunkeln (Nachtblindheit)</td></tr>
    <tr><th>B-Vitamine</th><td>Nerven, Gewinnung von Energie aus der Nahrung, Blutbildung</td><td>Vollkorn, Milch, Fleisch, Eier, Hülsenfrüchte</td><td>Müdigkeit, Nervenstörungen</td></tr>
    <tr><th>Vitamin C</th><td>Abwehr von Krankheiten, Wundheilung, gesundes Zahnfleisch</td><td>Paprika, Kiwi, Orangen, Brokkoli, Kartoffeln</td><td>Skorbut: Zahnfleischbluten, schlechte Wundheilung</td></tr>
    <tr><th>Vitamin D</th><td>feste Knochen und Zähne (hilft beim Einbau von Calcium)</td><td>Seefisch, Eier; die Haut bildet es mit Sonnenlicht</td><td>weiche, verformte Knochen</td></tr>
  </tbody>
</table></div>

<h2>Vitamine schonen</h2>
<p>Viele Vitamine sind empfindlich. <strong>Hitze, Licht und Luft</strong> zerstören sie. Wasserlösliche Vitamine gehen beim Kochen ins Kochwasser über, das oft weggeschüttet wird. Deshalb sollte man Obst und Gemüse möglichst frisch essen, erst kurz vor dem Essen klein schneiden und nur kurz garen, zum Beispiel dünsten statt lange kochen. Möhren sollte man mit etwas Öl essen, denn Vitamin A ist fettlöslich.</p>
<p>Wer abwechslungsreich isst und täglich Obst und Gemüse zu sich nimmt, bekommt in der Regel genug Vitamine. Zusätzliche Vitamintabletten sind für gesunde Kinder meist nicht nötig. Von den fettlöslichen Vitaminen kann zu viel sogar schaden, weil der Körper sie speichert.</p>
""",
"einfach": """
<p class="lead">Vitamine braucht der Körper nur in kleinen Mengen. Aber er braucht sie regelmäßig.</p>
<h2>Was ist das?</h2>
<ul>
  <li>Vitamine sind lebenswichtige Stoffe.</li>
  <li>Sie liefern <strong>keine Energie</strong>.</li>
  <li>Es gibt 13 Vitamine.</li>
  <li>Sie haben <strong>Buchstaben</strong> als Namen, zum Beispiel A, C oder D.</li>
  <li>Der Körper kann sie fast alle nicht selbst herstellen.</li>
</ul>
<h2>Wichtige Vitamine</h2>
<div class="tabelle-scroll"><table>
  <thead><tr><th>Vitamin</th><th>Wofür?</th><th>Wo steckt es drin?</th></tr></thead>
  <tbody>
    <tr><th>Vitamin A</th><td>gutes Sehen, besonders im Dunkeln</td><td>Möhren, Spinat, Paprika, Milch</td></tr>
    <tr><th>B-Vitamine</th><td>für die Nerven und die Energie</td><td>Vollkorn, Milch, Fleisch, Eier</td></tr>
    <tr><th>Vitamin C</th><td>hilft gegen Krankheiten</td><td>Paprika, Kiwi, Orangen, Brokkoli</td></tr>
    <tr><th>Vitamin D</th><td>feste Knochen und Zähne</td><td>Seefisch, Eier; die Haut bildet es mit Sonnenlicht</td></tr>
  </tbody>
</table></div>
<h2>Gut zu wissen</h2>
<ul>
  <li>Hitze, Licht und Luft machen viele Vitamine kaputt.</li>
  <li>Obst und Gemüse am besten frisch essen oder nur kurz kochen.</li>
  <li>Fehlt ein Vitamin lange, wird man krank.</li>
  <li>Wer jeden Tag Obst und Gemüse isst, bekommt meistens genug Vitamine.</li>
</ul>
""",
"wusstest": "Früher waren Seefahrer oft monatelang ohne frisches Obst und Gemüse auf dem Meer. Viele bekamen Skorbut: Das Zahnfleisch blutete und Wunden heilten nicht. 1747 fand der Schiffsarzt James Lind heraus, dass Zitronen und Orangen dagegen helfen. Heute weiß man: Es fehlte Vitamin C. Übrigens enthält eine rote Paprika mehr Vitamin C als eine Zitrone.",
"merke": "Vitamine liefern keine Energie, sind aber lebenswichtig. Der Körper braucht sie nur in kleinen Mengen, aber regelmäßig. Viele Vitamine stecken in frischem Obst und Gemüse.",
"ideen": "Stelle zu jedem Vitamin einen kleinen Steckbrief vor: Lebensmittel, Aufgabe, Mangel. Erzähle die Geschichte der Seefahrer und des Skorbuts.",
},
# ------------------------------------------------------------------ Wasser
{
"slug": "wasser",
"titel": "Wasser",
"kurz": "Der Körper besteht zu mehr als der Hälfte aus Wasser",
"symbol": glas(32, 34, 0.9),
"ausfuehrlich": """
<p class="lead">Ohne Nahrung kann ein Mensch mehrere Wochen überleben, ohne Wasser nur wenige Tage. Wasser liefert keine Energie, ist aber das wichtigste Lebensmittel überhaupt.</p>

<h2>Wasser im Körper</h2>
<p>Der Körper eines Erwachsenen besteht zu etwa 60 Prozent aus Wasser, bei Babys sind es sogar etwa 75 Prozent. Wasser befindet sich in jeder Zelle. Das Blut besteht zum größten Teil aus Wasser.</p>

<h2>Aufgaben des Wassers</h2>
<ul>
  <li><strong>Lösungsmittel:</strong> Nährstoffbausteine, Mineralstoffe und viele Vitamine sind im Wasser gelöst. Nur so können sie aufgenommen und verteilt werden.</li>
  <li><strong>Transportmittel:</strong> Das Blut bringt Nährstoffe und Sauerstoff zu allen Zellen und transportiert Abfallstoffe ab.</li>
  <li><strong>Verdauung:</strong> Speichel und Verdauungssäfte bestehen fast nur aus Wasser. Der Körper bildet davon mehrere Liter am Tag. Den größten Teil holt er sich im Darm wieder zurück.</li>
  <li><strong>Kühlung:</strong> Bei Hitze oder Anstrengung schwitzt man. Wenn der Schweiß auf der Haut verdunstet, entzieht er dem Körper Wärme.</li>
  <li><strong>Ausscheidung:</strong> Die Nieren spülen Abfallstoffe mit dem Urin aus dem Körper.</li>
</ul>

<h2>Die Wasserbilanz</h2>
<p>Der Körper verliert jeden Tag Wasser: mit dem <strong>Urin</strong>, durch die <strong>Haut</strong> (Schweiß), mit der <strong>Atemluft</strong> und mit dem Stuhl. Bei Erwachsenen sind das zusammen etwa zweieinhalb Liter am Tag. Diese Menge muss wieder aufgenommen werden, damit die <span class="fachwort">Wasserbilanz</span> ausgeglichen ist. Ein Teil kommt aus der festen Nahrung, denn auch Lebensmittel enthalten Wasser. Den größten Teil müssen wir aber <strong>trinken</strong>. Kinder in eurem Alter sollten etwa 1 bis 1,5 Liter am Tag trinken, bei Hitze, Fieber oder Sport deutlich mehr.</p>

<h2>Zu wenig trinken</h2>
<p>Das Durstgefühl meldet sich erst, wenn dem Körper bereits Wasser fehlt. Schon ein kleiner Wassermangel führt zu <strong>Kopfschmerzen, Müdigkeit</strong> und schlechter <strong>Konzentration</strong>. Deshalb sollte man regelmäßig über den Tag verteilt trinken, nicht erst bei Durst. Am besten geeignet sind Leitungswasser, Mineralwasser und ungesüßter Tee. Limonaden, Eistee und Säfte enthalten viel Zucker: In einem Liter Limonade können umgerechnet über 30 Stück Würfelzucker stecken.</p>
""",
"einfach": """
<p class="lead">Wasser ist lebenswichtig. Ohne Wasser überlebt man nur wenige Tage.</p>
<h2>Was ist das?</h2>
<ul>
  <li>Dein Körper besteht zu <strong>mehr als der Hälfte aus Wasser</strong>.</li>
  <li>Wasser ist in jeder Zelle und im Blut.</li>
  <li>Wasser liefert <strong>keine Energie</strong>.</li>
</ul>
<h2>Wo steckt es drin?</h2>
<ul>
  <li>Getränke: Wasser, Mineralwasser, ungesüßter Tee</li>
  <li>Lebensmittel: Gurke, Wassermelone, Tomaten, Obst</li>
</ul>
<h2>Wofür ist es wichtig?</h2>
<ul>
  <li><strong>Transport:</strong> Das Blut bringt Nährstoffe und Sauerstoff zu den Zellen.</li>
  <li><strong>Kühlen:</strong> Schweiß kühlt die Haut.</li>
  <li><strong>Verdauung:</strong> Speichel und Verdauungssäfte sind fast nur Wasser.</li>
  <li><strong>Ausscheiden:</strong> Mit dem Urin kommen Abfallstoffe raus.</li>
</ul>
<h2>Gut zu wissen</h2>
<ul>
  <li>Du verlierst jeden Tag Wasser: durch Schwitzen, Atmen und auf der Toilette.</li>
  <li>Trinke etwa <strong>1 bis 1,5 Liter</strong> am Tag. Bei Hitze oder Sport mehr.</li>
  <li>Am besten ist Wasser. Limonade hat viel Zucker.</li>
  <li>Zu wenig trinken: Kopfschmerzen, Müdigkeit, schlechte Konzentration.</li>
</ul>
""",
"wusstest": "Auch Lebensmittel enthalten Wasser. Eine Gurke und eine Wassermelone bestehen zu über 90 Prozent aus Wasser.",
"merke": "Wasser liefert keine Energie, ist aber lebenswichtig. Es transportiert Stoffe, kühlt den Körper und hilft bei der Verdauung. Man sollte regelmäßig trinken, am besten Wasser.",
"ideen": "Zeige mit Wasserflaschen, wie viel du am Tag trinken solltest. Zeige mit Würfelzucker, wie viel Zucker in einem Glas Limonade steckt.",
},
]

for _it in INFOTEXTE:
    Z.SYMBOLE[_it["slug"]] = _it["symbol"]
    _it["inhalt"] = f"""
<div class="fassung-wahl nicht-drucken" role="group" aria-label="Textfassung wählen">
  <button type="button" class="knopf" data-fassung="ausfuehrlich" aria-pressed="true">Ausführlich</button>
  <button type="button" class="knopf" data-fassung="einfach" aria-pressed="false">Einfache Sprache (Stichpunkte)</button>
</div>
<div class="fassung" data-fassung="ausfuehrlich">
{_it["ausfuehrlich"]}
</div>
<div class="fassung" data-fassung="einfach">
{_it["einfach"]}
</div>

<div class="wusstest"><strong>Wusstest du?</strong>
<p>{_it["wusstest"]}</p></div>

<div class="merke"><strong>Das Wichtigste</strong>
<p>{_it["merke"]}</p></div>

<div class="wusstest"><strong>Ideen für deine Präsentation</strong>
<p>{_it["ideen"]}</p></div>
"""
