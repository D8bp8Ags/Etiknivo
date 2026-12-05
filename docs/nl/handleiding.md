# Handleiding Etiknivo

*[English version](../en/user-guide.md)*

Etiknivo maakt en print etiketten op de Action Fichero 5836, standaard 30 × 14 mm en ook andere maten. Deze handleiding legt uit hoe je de app gebruikt. Installeren staat in de [README](../../README.md); technische details staan in [Ontwikkelen](ontwikkelen.md).

- [Het venster](#het-venster)
- [De printer verbinden](#de-printer-verbinden)
- [Een label maken en bewerken](#een-label-maken-en-bewerken)
- [Specificaties en gekoppelde velden](#specificaties-en-gekoppelde-velden)
- [Pictogrammen en afbeeldingen](#pictogrammen-en-afbeeldingen)
- [QR-code en barcode](#qr-code-en-barcode)
- [Sjablonen: kant-en-klare layouts](#sjablonen-kant-en-klare-layouts)
- [Vrije layout: elementen slepen](#vrije-layout-elementen-slepen)
- [Afdrukken](#afdrukken)
- [Een andere etiketrol](#een-andere-etiketrol)
- [Kalibreren](#kalibreren)
- [De bibliotheek beheren](#de-bibliotheek-beheren)
- [Labeloverzicht](#labeloverzicht)
- [Inhoud per bakje](#inhoud-per-bakje)
- [Importeren, exporteren en back-up](#importeren-exporteren-en-back-up)
- [Taal en thema](#taal-en-thema)
- [Nieuwe versies](#nieuwe-versies)
- [Problemen oplossen](#problemen-oplossen)
- [Sneltoetsen](#sneltoetsen)

## Het venster

![Het hoofdvenster](../img/nl/main-window.png)

Het venster heeft drie delen:

- **Links de bibliotheek**: al je labels als kaartjes met een echt printvoorbeeld. Bovenaan zoek je, kies je een categorie en hoe er gesorteerd wordt.
- **In het midden de voorbeelden**. *Ontwerp* toont het label zoals je het ontwerpt; de gearceerde randen kan de printer niet bedrukken en de stippellijn is de veilige marge. *Printerraster* toont exact de zwarte en witte puntjes die naar de printer gaan. Daaronder staat of alle tekst past.
- **Rechts de inspector** met twee tabbladen: *Ontwerp* (tekst, lettertype, layout) en *Printer* (verbinden, dichtheid, kalibratie).

Bovenaan staat de werkbalk met nieuw, dupliceren, hernoemen, verwijderen, ongedaan maken en opnieuw. Rechts daarvan zie je de printerstatus, de knop **Wachtrij** en de blauwe knop **Afdrukken**.

## De printer verbinden

![Het tabblad Printer met de wachtrij](../img/nl/printer-and-queue.png)

1. Zet de Fichero aan.
2. Open rechts het tabblad **Printer** en klik **Zoeken**. Met *Alleen labelprinters tonen* aan zie je alleen printers die Etiknivo kent.
3. Kies `FICHERO_5836` in de lijst en klik **Verbinden**, of dubbelklik erop. Etiknivo onthoudt de printer.

**De volgende keer** hoef je niet meer te zoeken: zet de printer aan en kies **Printer → Verbinden met laatste printer** (of klik **Verbinden** op het tabblad zonder iets in de lijst te kiezen). Etiknivo zoekt dan zelf naar die ene printer. **Andere printer zoeken…** heb je alleen nodig voor een andere of tweede printer.

Onder *Status* zie je de batterij en of de printer klaar is. Is het deksel open of het papier op, dan staat dat daar ook, en stopt het afdrukken tot het opgelost is.

De eerste keer vraagt macOS om toestemming voor Bluetooth. Geef die aan de app waarmee je Etiknivo start (de app zelf, of Terminal als je `uv run` gebruikt). Op Windows en Linux hoeft dat niet; zet daar alleen Bluetooth aan.

**Zonder printer werken.** Zet *Simulatieprinter gebruiken* aan. De app doet dan alles alsof er een printer is, maar drukt niets af. Overal staat "(simulatie)" bij, zodat je het niet vergeet.

## Een label maken en bewerken

Klik **+** in de werkbalk (⌘N). Je kiest een categorie en het label opent in de inspector.

### Gegevens

- **Naam**: hoe het label in de bibliotheek heet.
- **Lade-ID**: bijvoorbeeld `A14`, om op te sorteren. Komt niet op het etiket, tenzij je `{Lade}` in een tekstregel zet.
- **Categorie**: groepeert labels in de bibliotheek. Kies een bestaande of typ een nieuwe.
- **Layout**: **Regels** of **Vrij**. Bij *Regels* staan er tot drie tekstregels onder elkaar, met een QR-code of barcode en een pictogram ernaast. Bij *Vrij* zet je losse elementen waar je wilt (zie [Vrije layout](#vrije-layout-elementen-slepen)).
- **Sjabloon** (alleen bij *Regels*): een kant-en-klare indeling, zoals *Zwarte balk met categorie* of *QR-code links* (zie [Sjablonen](#sjablonen-kant-en-klare-layouts)). *Regels onder elkaar* is de gewone indeling.
- **Regels** (alleen bij *Regels*): de snelknoppen **1**, **2** en **3** zetten regels aan of uit.

| Knop | Regels op het etiket |
|---|---|
| 1 | alleen de hoofdregel |
| 2 | hoofdregel en onderregel |
| 3 | bovenregel, hoofdregel en onderregel |

De snelknoppen veranderen alleen welke regels aan staan. Tekst, lettertype, grootte en uitlijning van elke regel blijven bewaard. Je kunt een regel ook zelf aan- of uitvinken; staat er een combinatie aan die bij geen knop hoort, dan is geen knop gekozen.

### Tekstregels

Onder **Tekst** staat elke regel (Bovenregel, Hoofdregel, Onderregel) op één rij: het vinkje zet hem aan of uit, daarnaast typ je de tekst en voeg je met { } een veld in. Het knopje met de schuifjes klapt het lettertype, de grootte, de stijl (vet en cursief) en de uitlijning van die regel uit; met de muis erboven zie je ze ook zonder uitklappen.

Het paneel rechts bestaat uit secties: Label, Tekst, QR-code of barcode, Pictogram, Specificaties en notities, en Opmaak. Met een klik op de titel klap je een sectie in of uit; Etiknivo onthoudt dat. Een ingeklapte sectie toont achter de titel kort wat erin staat, bijvoorbeeld *QR-code · links midden · {Lade}*.

Onder de regels vind je instellingen voor het hele label: verticale uitlijning, regelafstand, marges, *Tekst automatisch passend maken* (een regel die te breed is wordt kleiner; passen de regels niet onder elkaar, dan worden ze samen kleiner) met *Zelfde lettergrootte binnen de categorie*, rotatie, een rand rond het etiket, een dunne lijn tussen de tekstregels en wit-op-zwart. **Standaardwaarden herstellen** onderaan de sectie zet je die instellingen voor dit label in één keer terug naar de standaard (regelafstand 0,5 mm, marges 0 mm, midden, 0°, passend maken en zelfde lettergrootte aan, de rest uit). De knop is grijs als alles al op de standaard staat; ⌘Z draait het terug.

De grootte die je per regel kiest is het maximum. Is een regel te breed, dan wordt alleen die regel kleiner; de andere regels houden hun grootte. Elke regel houdt de ruimte van zijn gekozen grootte, dus een kleiner gemaakte regel blijft in het midden van zijn plek staan en de andere regels schuiven niet.

Met *Zelfde lettergrootte binnen de categorie* aan (standaard) krijgen alle labels in dezelfde categorie per regel dezelfde lettergrootte: de kleinste die een van hen nodig heeft. Zo ziet een ladekast er rustig uit. Er zijn geen uitzonderingen: één label met een lange tekst maakt die regel op de hele categorie kleiner. Wil je dat niet, zet de optie dan uit bij dat ene label. Alleen regels met dezelfde ingestelde grootte worden vergeleken. De regels staan op elk label op dezelfde hoogte, ook als het ene woord een g of p heeft en het andere niet. Zet je het uit, dan wordt elk label zo groot als het zelf past. Onder de regel zie je welke grootte het werd, bijvoorbeeld *13,3 pt, gelijk aan de rest van de categorie*.

Bij *Rotatie* kun je de tekst ook een kwartslag draaien: **90°** leest van onder naar boven, **270°** van boven naar onder. Dat is handig voor smalle laden of als je het etiket rechtop plakt. De regels staan dan onder elkaar over de lengte van het etiket. Omdat het etiket maar 12 mm breed is, worden ze vaak kleiner; kort de tekst in als dat te klein wordt.

Speciale tekens zoals Ω, µ, °, ×, ¼ en ″ werken gewoon. Heeft het gekozen lettertype een teken niet, dan gebruikt Etiknivo DejaVu Sans voor dat teken en meldt dat onder het voorbeeld.

### Opslaan en herstellen

Wat je verandert is eerst een concept. In de bibliotheek krijgt het label een blauwe stip, en onderaan de inspector staat dat er niet-opgeslagen wijzigingen zijn.

- **Opslaan** (⌘S) bewaart het label in de bibliotheek.
- **Herstellen** zet het label terug naar de laatst opgeslagen versie.

Kies je een ander label of sluit je de app terwijl er een concept is, dan vraagt Etiknivo of je wilt opslaan, weggooien of annuleren. **Ongedaan maken** (⌘Z) en **Opnieuw** (⇧⌘Z) werken op alle wijzigingen, ook op verwijderen en importeren.

Je kunt een concept ook afdrukken zonder het eerst op te slaan; er wordt dan gedrukt wat je op het scherm ziet.

## Specificaties en gekoppelde velden

Onderaan het tabblad *Ontwerp* staan **Specificaties** en **Notities**.

Specificaties staan in een tabel met een **naam** en een **waarde**. Klik op **+ Specificatie** en vul bijvoorbeeld in:

| Naam | Waarde |
|---|---|
| Spanning | 50 V |
| Tolerantie | 10% |
| Behuizing | 0805 |

Typ in een tekstregel `{Spanning}` en op het etiket verschijnt `50 V`. Sneller: klik op **{ }** achter de specificatie en kies in welke regel hij moet. De knop **{ }** naast een tekstveld werkt ook: die toont bovenaan de specificaties van dit label en daaronder de velden die elk label heeft, elk met een korte uitleg. Pas je later de waarde aan, dan verandert het etiket vanzelf mee. Hoofdletters maken niet uit.

De accolades horen alleen in de tekstregel, niet in de tabel en niet in de notities. Typ je ze toch in de naam van een specificatie, dan negeert Etiknivo ze. Staat er een `{veld}` in een waarde of in de notities, dan krijg je een oranje melding, want daar wordt niets ingevuld.

Naast je eigen specificaties werken altijd `{Naam}`, `{Lade}` en `{Categorie}`. Voor eigen sjablonen zijn er ook velden voor de delen van het label, zoals `{Hoofdregel}` en `{Code}` (zie [Eigen sjablonen](#eigen-sjablonen)). Een veld dat niet bestaat blijft als tekst staan en geeft een waarschuwing onder het voorbeeld, zodat je een tikfout meteen ziet.

### Datum en volgnummer

Drie velden worden pas bij het afdrukken ingevuld:

| Veld | Wordt | Voorbeeld |
|---|---|---|
| `{Datum}` | de datum van vandaag | 24-10-2026 |
| `{Nr}` | het nummer van dit exemplaar binnen de opdracht | 1, 2, 3 … |
| `{Aantal}` | het aantal exemplaren van de opdracht | 3 |

Print je 3 exemplaren van een label met `Doos {Nr}/{Aantal}`, dan krijg je *Doos 1/3*, *Doos 2/3* en *Doos 3/3*. Elke afdruk telt opnieuw vanaf 1. In het voorbeeld en bij exporteren zie je exemplaar 1 van 1. Heb je zelf een specificatie die *Aantal* (of *Datum*, *Nr*) heet, dan gebruikt het etiket jouw waarde.

**Notities** zijn alleen voor jezelf, bijvoorbeeld waar je iets besteld hebt. Ze komen niet op het etiket. Het veld groeit mee met je tekst. Links (zoals een webadres of e-mailadres) worden onderstreept: ⌘-klik op een link opent hem, en onder het veld staan ze ook nog eens klikbaar onder *Openen*. Specificaties en notities zijn wel doorzoekbaar en verschijnen als tooltip als je met de muis boven een label in de bibliotheek hangt.

## Pictogrammen en afbeeldingen

Onder *QR-code of barcode* staat **Pictogram**. Bij *Soort* kies je:

- **Symbool**: een van de 70 ingebouwde symbolen. De keuzelijst deelt ze in per categorie:
  - *Elektronica*: weerstand, potmeter, condensator, elco, spoel, diode, LED, transistor, IC, kristal, zekering, schakelaar, aarde, luidspreker, antenne, drukknop, draaiknop, ontwikkelbord en breadboard.
  - *Stroom en kabels*: batterij, batterijcel, spanning, lamp, stopcontact, stekker, USB, connector, kabel en krimpkous.
  - *Bevestiging*: schroef, bout, moer, ring, spijker, plug, haak en veer.
  - *Gereedschap*: hamer, schroevendraaier, steeksleutel, zaag, liniaal en boor.
  - *Huis en keuken*: huis, pot, fles, mok, bestek, vriezer, vlam, water en plant.
  - *Kantoor en opslag*: doos, map, document, envelop, potlood, schaar, boek, label en sleutel.
  - *Aanduidingen*: let op, verboden, informatie, vinkje, kruis, deze kant boven, breekbaar, ster en hart.
- **Eigen afbeelding**: klik **Afbeelding kiezen…** en kies een PNG, JPG of SVG, bijvoorbeeld je logo. Etiknivo maakt hem zwart-wit, haalt witte randen weg en bewaart hem in het label zelf. Het originele bestand heb je daarna niet meer nodig, en de afbeelding gaat mee in exports en back-ups.

Met *Plaats* zet je het pictogram links of rechts van de tekst, en daar boven, in het midden (standaard) of onder: *Links boven*, *Links midden*, *Links onder*, *Rechts boven*, *Rechts midden* of *Rechts onder*. Met **Grootte** kies je *Klein*, *Middel* (standaard) of *Groot*, net als bij de QR-code. De tekst schuift opzij en wordt zo nodig kleiner. Een passend symbool voor al je labels tegelijk kies je met [Label → Pictogrammen…](#pictogrammen-kiezen). Staan een QR-code en een pictogram aan dezelfde kant op dezelfde hoogte, dan komt de QR-code aan de buitenkant en het pictogram ernaast. Kies je aan dezelfde kant verschillende hoogtes, bijvoorbeeld de QR-code *Links boven* en het pictogram *Links onder*, dan staan ze **onder elkaar** in één kolom. Wat het hoogst staat komt bovenaan; *Boven* zit tegen de bovenrand, *Onder* tegen de onderrand en *Midden* sluit direct aan op de ander. Zo houdt de tekst meer breedte over. De QR-code gaat voor: het pictogram wordt zo nodig kleiner.

Afbeeldingen met veel kleine details of zachte kleurverlopen worden op 12 mm vaak onduidelijk. Eenvoudige vormen met dikke lijnen werken het best.

## QR-code en barcode

Onder de tekstregels staat **QR-code of barcode**. Bij *Soort* kies je:

- **QR-code**: een vierkante code naast de tekst, om met je telefoon te scannen. De tekst schuift opzij en wordt zo nodig kleiner. Met **Plaats** zet je de code links of rechts, boven, in het midden (standaard) of onder, net als het pictogram. Met **Grootte** kies je *Klein*, *Middel* (standaard) of *Groot*. Klein laat de meeste ruimte voor tekst en scant met een telefoon nog prima bij een korte inhoud zoals `{Lade}`; Groot scant het makkelijkst.
- **Barcode (Code 128) onderaan**: een streepjescode onder de tekst, voor een handscanner. Alle regels blijven staan en worden zo nodig kleiner; met minder regels (knoppen 1/2/3) wordt de tekst groter.

Bij *Inhoud* zet je wat de code bevat. Standaard is dat `{Lade}`, de lade-ID. Velden werken net als in de tekstregels, dus met een specificatie `Datasheet: https://…` en als inhoud `{Datasheet}` opent de QR-code die link. Een onbekend veld geeft een waarschuwing en dan wordt er geen code gedrukt, zodat je nooit een code met `{…}` erin print.

Hoe korter de inhoud, hoe groter de blokjes of streepjes en hoe makkelijker het scant. Een QR-code past tot 134 tekens, maar tot ongeveer 40 tekens scant hij het best. Een barcode past tot ongeveer 15 tekens (cijfers het dubbele) en kan alleen letters, cijfers en leestekens zonder accenten bevatten; Ω of µ geven een waarschuwing.

Etiknivo maakt QR-codes en barcodes zelf, zonder externe bibliotheek of internet.

## Sjablonen: kant-en-klare layouts

![De sjabloonkiezer](../img/nl/sjablonen.png)

Bij **Sjabloon** kies je met één klik een indeling zoals professionele bak-, magazijn- en 5S-labels die gebruiken. Het sjabloon bepaalt waar alles staat en hoe groot het is; de tekst komt gewoon uit je regels, het lade-ID, de QR-code en het pictogram. Verander je een regel, dan verandert het etiket mee. Een sjabloon werkt op elke etiketrol, want de vakken schalen mee.

| Sjabloon | Wat het doet | Waarom |
|---|---|---|
| Regels onder elkaar | de gewone indeling, met pictogram en code ernaast | |
| Grote lade-ID links | lade-ID groot in een kader links, de regels links uitgelijnd ernaast | zoals magazijnlabels: je vindt het vak terug en zet het terug zonder te lezen |
| Grote hoofdregel | hoofdregel zo groot mogelijk, bovenregel linksboven, lade-ID rechtsboven | je zoekt op waarde (10 kΩ, M3), niet op naam |
| Zwarte balk met bovenregel | bovenregel en lade-ID wit op een zwarte balk | groepeert de kast; wit-op-zwart vervangt een kleurcode |
| Pictogram links | pictogram over de volle hoogte, een lijn, dan de tekst | 5S: herkennen vóór lezen |
| QR-code links | QR-code met de inhoud leesbaar eronder | werkt ook als scannen niet lukt |
| Specificaties in vakjes | boven- en hoofdregel als kop, de onderregel in vakjes | dezelfde eigenschap staat altijd op dezelfde plek |
| Hoofdregel extra groot | alleen de hoofdregel, zo groot als past | één woord dat het vak onderscheidt |
| Pictogram, tekst en QR-code (lang etiket) | pictogram, tekst met zwarte balk, QR-code naast elkaar | bedoeld voor lange labels (40 of 50 mm) |
| Zwarte balk met categorie | categorie en pictogram wit op een zwarte balk; eronder bovenregel met lade-ID rechts, hoofdregel groot, onderregel klein | de balk groepeert de kast, de hoofdregel houdt de meeste ruimte |
| Zwarte balk met categorie en lade-ID | als *rustig*, maar het lade-ID staat wit in de balk naast het pictogram | het witte deel is helemaal voor de tekst; op smalle rollen gaat het lade-ID naar het witte deel |
| Zwarte balk, grote lade-ID links | als *rustig*, met het lade-ID groot in een kader links | het vak lees je van een afstand in de kast |
| Zwarte balk, QR-code rechts | als *rustig*, met rechts een QR-code van het lade-ID en het lade-ID eronder | voor wie met de telefoon scant |

Goed om te weten:

- **Specificaties in vakjes**: scheid de vakjes in de onderregel met `|`, bijvoorbeeld `Ø 3 mm | THT | 20 mA | 2,0 V`. Zonder `|` staat de hele onderregel in één vak.
- **Pictogram links**, **Pictogram, tekst en QR-code (lang etiket)** en de vier **Zwarte balk met bovenregel**-sjablonen kiezen zelf een passend symbool als het label nog geen pictogram had. Bij **QR-code links**, **Pictogram, tekst en QR-code (lang etiket)** en **Zwarte balk, QR-code rechts** staat de inhoud van de code standaard op `{Lade}`. Kies je daarna een sjabloon dat ze niet gebruikt (bijvoorbeeld weer *Regels onder elkaar*), dan gaat wat het sjabloon zelf aanzette weer uit. Een pictogram dat je zelf had gekozen of daarna zelf veranderde, blijft staan.
- Met *Zelfde lettergrootte binnen de categorie* aan krijgen labels met hetzelfde sjabloon in een categorie per onderdeel dezelfde lettergrootte, zodat de kast er rustig uitziet.
- **Voortbouwen op een sjabloon**: een sjabloon is een startpunt. Bij het kiezen krijgen de regels de lettergrootte, vet en uitlijning van het sjabloon; daarna pas je die gewoon aan in *Tekst*. De lettergrootte is de grootste grootte in het vak: past de tekst niet, dan wordt hij kleiner. Ook de marges (maken het sjabloon kleiner), *Wit op zwart*, de rand en de grootte (Klein, Middel, Groot) van het pictogram en de QR-code werken. Wat het sjabloon zelf bepaalt (verticaal, regelafstand, rotatie, de lijn tussen regels en de plaats van pictogram en code) is grijs, met de reden erbij. **Sjabloonwaarden herstellen** zet je wijzigingen terug; ga je terug naar *Regels onder elkaar*, dan krijgen de regels hun opmaak van vóór het sjabloon terug.
- **Onderdelen uitzetten**: bij **QR-code links**, **Pictogram, tekst en QR-code (lang etiket)** en **Zwarte balk, QR-code rechts** zet je *Soort* onder *QR-code of barcode* op *Geen* om de QR-code weg te laten, of zet je *Tekst onder de QR-code* uit; de rest van het etiket schuift mee en wordt groter. Een barcode kan niet in een sjabloon. Bij de sjablonen die het lade-ID als eigen tekst tonen, staat naast *Lade-ID* het vinkje **Op het etiket**: uit haalt het lade-ID van het etiket, maar het blijft bewaard (bijvoorbeeld voor `{Lade}` in de QR-code). Een pictogram zet je net zo uit met *Soort: Geen*.
- **Kleine aanpassingen**: kies daarna **Vrij**. Je krijgt dan precies de elementen van het sjabloon, die je kunt verschuiven of vergroten.
- Met **Opmaak overnemen → Layout** of de kolom **Sjabloon** in *Labels bewerken* geef je veel labels tegelijk hetzelfde sjabloon.

![Een etiket met een sjabloon](../img/nl/sjabloon-resultaat.png)

### Eigen sjablonen

Past geen van de sjablonen precies, maak dan je eigen sjabloon. Klik onder *Sjabloon* op **Eigen sjablonen…** (of kies *Label → Eigen sjablonen…*). Er opent een apart venster.

![Het venster Eigen sjablonen](../img/nl/sjablooneditor.png)

- De lijst links toont eerst **je eigen sjablonen** en daaronder de **kant-en-klare**. Klik op een kant-en-klaar sjabloon om het te bekijken; veranderen kan niet, en er wordt niets aangemaakt.
- **Nieuw…** vraagt een naam en waarmee je begint: een leeg sjabloon, een van je eigen sjablonen of een kant-en-klaar sjabloon, met een voorbeeld ernaast. Pas na **OK** bestaat het nieuwe sjabloon; **Annuleren** laat niets achter.

  ![Een nieuw sjabloon: naam en begin](../img/nl/sjabloon-nieuw.png)

- **Dupliceren…** werkt hetzelfde, met het getoonde sjabloon als begin. Zo maak je van een kant-en-klaar sjabloon een eigen versie die je kunt aanpassen.
- **Ongedaan maken** en **Opnieuw** (Ctrl+Z en Ctrl+Shift+Z, of Cmd op de Mac) werken in het venster, ook vlak na het opslaan. Ctrl+S slaat op.
- Je bewerkt het sjabloon zoals de vrije layout: sleep een onderdeel om het te verplaatsen en sleep het hoekje rechtsonder om het groter of kleiner te maken. Rechts staan de precieze maten, het lettertype en de grootte.
- Tijdens het slepen lijnt een onderdeel uit aan de randen en het midden van de andere onderdelen en van het printbare gebied. Een roze lijn laat zien waaraan. Houd Alt (Option op de Mac) ingedrukt om vrij te slepen. Dit werkt ook in de vrije layout.
- **Onderdeel toevoegen** zet een deel van het label neer: bovenregel, hoofdregel, onderregel, lade-ID, QR-code, de tekst onder de QR-code of het pictogram van het label.
- Een tekst toont wat elk label heeft via velden: `{Bovenregel}`, `{Hoofdregel}`, `{Onderregel}`, `{Lade}`, `{Code}`, `{Laderij}` en `{Ladenummer}` (de A en de 17 van A17), en `{Cel 1}` tot `{Cel 6}` (de delen van de onderregel tussen `|`). Typ je een regel in hoofdletters, zoals `{BOVENREGEL}`, dan staat hij in hoofdletters op het etiket. Je kunt ze ook mengen met gewone tekst, zoals `Lade {Lade}`.
- Een tekst met precies één regel krijgt de opmaak van die regel. Per label pas je die dan gewoon aan, net als bij de kant-en-klare sjablonen.
- **Opslaan als sjabloon…** (menu *Label*) maakt een eigen sjabloon van het label dat open staat: de regels, het lade-ID, de code en het pictogram worden velden, zodat andere labels er hun eigen tekst in krijgen.
- **Opslaan** bewaart je wijzigingen in het sjabloon. Het staat daarna onderaan de sjabloonkiezer, met een voorbeeld, en ook in de kolom *Sjabloon* van *Labels bewerken*. Verander je een sjabloon later, dan veranderen alle labels die het gebruiken mee.
- Je hernoemt een sjabloon door de naam te wijzigen en op te slaan. **Verwijderen** vraagt eerst om bevestiging; labels met dat sjabloon krijgen weer *Regels onder elkaar*.
- QR-code, tekst onder de QR-code, lade-ID en pictogram zet je per label uit, zoals bij de kant-en-klare sjablonen. In een eigen sjabloon blijft hun vak dan leeg; de rest schuift niet op.
- Een eigen sjabloon schaalt mee op een andere etiketrol. Het gaat mee in de back-up en in *Exporteren → Bibliotheek (JSON)*, en komt bij importeren weer terug.

## Vrije layout: elementen slepen

Wil je meer vrijheid dan drie regels onder elkaar, kies dan bij *Layout* **Vrij**. Wat er op het etiket staat (de regels, de QR-code of barcode en het pictogram) wordt dan omgezet in losse **elementen** op precies dezelfde plek. Het etiket ziet er dus eerst hetzelfde uit.

- **Selecteren en slepen**: klik een element in het ontwerp en sleep het. Het blauwe hoekje rechtsonder maakt het groter of kleiner. Alles springt per dot (0,125 mm), dus wat je ziet is precies wat er geprint wordt. Komt een rand of het midden dicht bij die van een ander element of van het printbare gebied, dan lijnt het element daaraan uit en zie je een roze hulplijn. Met Alt (Option) ingedrukt sleep je vrij.
- **Toetsen**: de pijltjes schuiven het geselecteerde element 1 dot, met Shift 1 mm. Delete verwijdert het.
- **Toevoegen**: met **Toevoegen ▾** onder de lijst kies je een tekst, QR-code, barcode, symbool, afbeelding, lijn, kader of een vlak *wit op zwart*. Met ▲ en ▼ schuif je het gekozen element omhoog of omlaag in de lijst. Overlappen elementen, dan ligt wat lager in de lijst staat erbovenop.
- **Instellen**: onder de lijst staan de plaats en grootte in mm en, afhankelijk van het element, de inhoud, het lettertype, het symbool of de afbeelding.

Tekst wordt zo groot als je instelt, maar krimpt als hij niet in zijn vak past. Codes, symbolen en afbeeldingen worden zo groot mogelijk in hun vak gezet. Een symbool vult zijn vak tot aan de rand, zonder witruimte eromheen. Een **lijn** vult zijn hele vak, dus een plat vak is een streep en een vierkant vak een zwart blok. Een **kader** is een rand van 1 dot om het vak. Een vlak **wit op zwart** keert alles om wat eronder ligt, zoals de kopbalk van een sjabloon. Velden zoals `{Lade}`, `{Datum}` en `{Nr}` werken in alle tekst en codes.

Ga je terug naar *Regels*, dan krijg je je drie regels terug zoals ze waren. De elementen blijven bewaard voor als je weer *Vrij* kiest. Heb je de regels intussen veranderd, dan vraagt Etiknivo of je de elementen **opnieuw wilt maken** uit de regels of je **vorige vrije layout wilt houden**. In de vrije layout gelden marges, regelafstand en rotatie niet, want je zet alles zelf neer. Met **Opmaak overnemen → Layout** krijgen andere labels dezelfde elementen. Gebruik velden zoals `{Naam}` en `{Lade}` in de tekst, dan toont elk label zijn eigen gegevens.

## Afdrukken

Er zijn vier manieren om af te drukken, allemaal in het menu **Afdrukken** en in het pijltje naast de blauwe knop:

- **Huidig label** (⌘P), ook via de blauwe knop rechtsboven.
- **Selectie** (⇧⌘P): de labels die je in de bibliotheek hebt geselecteerd. Selecteer meerdere labels met ⌘-klik of ⇧-klik.
- **Categorie**: alle labels uit één categorie.
- **Alle labels**.

![Het afdrukvoorbeeld](../img/nl/print-preview.png)

Je ziet eerst een voorbeeld met precies wat er geprint wordt. Per label stel je het aantal exemplaren in, en onderaan de printdichtheid (licht, normaal of donker). Bij *Let op* staat het als tekst niet past of een veld onbekend is.

Na **Afdrukken** gaan de labels naar de **wachtrij** (knop *Wachtrij* rechtsboven, of Weergave → Printwachtrij). De wachtrij drukt ze één voor één af en toont per opdracht de voortgang:

- **Stop** pauzeert na het huidige etiket. De opdracht blijft in de wachtrij staan; **Hervat** gaat verder met het volgende exemplaar, dus wat al geprint is wordt niet opnieuw geprint. Stuur je nieuwe labels naar de printer terwijl de wachtrij gepauzeerd is, dan blijft hij gepauzeerd tot je **Hervat** klikt.
- Gaat er iets mis (deksel open, papier op, verbinding weg), dan stopt de wachtrij. Los het op en klik **Opnieuw proberen**: de opdracht gaat verder bij het exemplaar dat niet geprint is.
- **Annuleer** haalt wachtende opdrachten weg; de opdracht die op dat moment print gaat door (gebruik daarvoor **Stop**). **Wis klaar** ruimt afgeronde op.
- **Verbreken** tijdens het printen vraagt eerst of je wilt stoppen; de printer maakt dan het huidige etiket af.

Het standaard aantal exemplaren en de standaarddichtheid stel je in op het tabblad *Printer*. Kleine tekst is vaak beter leesbaar op *Licht* of *Normaal* dan op *Donker*.

### Afdrukgeschiedenis

**Afdrukken → Afdrukgeschiedenis…** toont welke labels wanneer zijn geprint, met het aantal exemplaren en de dichtheid. Zoek op lade of naam, en vink *Simulatie verbergen* aan om alleen echte afdrukken te zien.

Selecteer een of meer regels en klik **Opnieuw afdrukken…** (of dubbelklik). Je krijgt het gewone afdrukvoorbeeld met hetzelfde aantal en dezelfde dichtheid als toen. Het label wordt geprint zoals het nu is, dus met je latere wijzigingen. Verwijderde labels staan grijs in de lijst en kun je niet opnieuw afdrukken. Testlabels en kalibratietests komen niet in de geschiedenis.

De geschiedenis bewaart de laatste 1000 opdrachten in `print_history.json` in de datamap.

## Een andere etiketrol

Zit er een rol met een andere maat in de printer, kies die dan op het tabblad *Printer* bij **Etiketrol**. In de lijst staan de gangbare maten, bijvoorbeeld 30 × 14, 40 × 14, 50 × 14 en 40 × 12 mm. Staat jouw maat er niet bij, kies dan **Aangepast…** en vul de lengte en hoogte van één etiket in, zonder de tussenruimte. De lengte is de richting waarin het papier uit de printer komt.

De keuze geldt voor alle labels. Het ontwerp, de voorbeelden, de kaartjes in de bibliotheek en het afdrukken passen zich meteen aan. De tekst van je labels blijft gewoon staan; met *Tekst automatisch passend maken* aan wordt hij vanzelf groter of kleiner. Etiknivo onthoudt de rol.

De printkop drukt maximaal 12 mm hoog. Is een etiket hoger, dan blijft er boven en onder een strook leeg; die is gearceerd in het ontwerp. Druk na het wisselen van rol een **Kalibratietest** af om te zien of alles goed staat.

## Kalibreren

Gebruik dit als de afdruk niet mooi in het midden van het etiket staat.

1. Kies op het tabblad *Printer* of in het menu **Printer** **Kalibratietest afdrukken**. Het etiket toont een kader rond het veilige gebied, middellijnen en een millimeterliniaal.
2. Kijk of de witruimte links en rechts, en boven en onder, gelijk is.
3. Open **Printer → Kalibratie-instellingen…** en verschuif de afdruk.

![Het kalibratievenster](../img/nl/calibration.png)

- **Links / rechts**: positief schuift de afdruk naar rechts, negatief naar links. 8 dots is 1 mm; het venster rekent het voor je om.
- **Omhoog / omlaag**: positief schuift naar beneden, negatief naar boven.
- **Zwartdrempel**: hoger maakt letters dikker en zwarter, lager dunner. Standaard 140.
- **Gladde randen**: hoe nauwkeurig letters naar printerdots worden omgezet. 4× is meestal goed.
- **Etiket ondersteboven afdrukken**: zet dit aan als labels ondersteboven uit de printer komen.

Druk daarna opnieuw een kalibratietest af om te controleren. De Fichero begint uit zichzelf ongeveer 1 mm te vroeg; daar corrigeert Etiknivo al voor, dus meestal is geen kalibratie nodig.

## De bibliotheek beheren

- **Zoeken** doorzoekt naam, tekst op het etiket, lade-ID, specificaties en notities.
- **Categorie** toont alleen labels uit één categorie.
- **Sorteren** op lade-ID, naam, categorie of laatst gewijzigd.
- Via de knop met schuifjes zet je **Groeperen per categorie** aan of uit.
- **Dupliceren** (⌘D) maakt een kopie om snel een vergelijkbaar label te maken.
- **Hernoemen** (F2) en **Verwijderen** werken ook op meerdere geselecteerde labels; verwijderen kun je ongedaan maken.

### Nieuwe labels in een categorie

Een nieuw label krijgt vanzelf de opmaak van het label dat je het laatst bewerkte in dezelfde categorie: layout, letters, opmaak, code en pictogram. De tekst begint leeg. Staat er een categoriefilter aan, dan gebeurt dat meteen bij **Nieuw label**. Kies je de categorie later, dan gebeurt het op dat moment, maar alleen als je de opmaak van het nieuwe label nog niet zelf hebt aangepast.

### Opmaak overnemen

Wil je dat een hele categorie er hetzelfde uitziet, maak dan één label mooi en kies **Label → Opmaak overnemen…** (of rechtsklik in de bibliotheek). Vink aan wat er mee moet:

- **Layout, sjabloon en lettertypen**: het sjabloon, welke regels zichtbaar zijn, lettertype, grootte, vet, cursief en uitlijning per regel.
- **Opmaak**: verticale uitlijning, regelafstand, marges, automatisch passend maken, rotatie, rand, lijnen tussen regels en wit-op-zwart.
- **QR-code of barcode**: soort, plaats en inhoud. Velden zoals `{Lade}` vullen zich per label in.
- **Pictogram**: symbool of afbeelding, de plaats en de grootte.

Kies daarna op welke labels het moet: de geselecteerde labels, alle labels in een categorie, of alle labels. De knop laat zien hoeveel labels er veranderen. De tekst, specificaties en notities van die labels blijven zoals ze waren. Klopt het resultaat niet, dan zet ⌘Z alles in één keer terug.

### Pictogrammen kiezen

Met **Opmaak overnemen** krijgt elk label hetzelfde pictogram. Wil je per lade een passend symbool, kies dan **Label → Pictogrammen…**. Het venster toont je categorieën met de labels eronder.

- **Per categorie**: klik op het pictogram naast een categorie (met ▾) en kies een symbool. Etiknivo stelt er een voor op basis van de naam (*Weerstanden* een weerstand, *Antennes* een antenne, *Dupont* een connector, enzovoort). Je keuze wordt onthouden: een nieuw label in die categorie krijgt dat pictogram ook. *Geen* betekent bewust geen pictogram.
- **Per label**: een label volgt zijn categorie (grijs, met ↳). Wil je iets anders, selecteer dan een of meer labels en kies **Eigen pictogram…**; **Volgt categorie** zet ze weer terug.
- **Meenemen of overslaan**: alleen aangevinkte labels worden aangepast. Vink een categorie aan of uit voor al haar labels, of selecteer meerdere labels (Shift-klik) en kies **Meenemen** of **Overslaan**.
- **Zoeken** bovenin beperkt de lijst; *Plaats* kiest links of rechts van de tekst voor labels die nog geen pictogram hadden.

Labels met een eigen afbeelding blijven zoals ze zijn. Heb je in de bibliotheek meer dan één label geselecteerd, dan zijn alleen die labels aangevinkt. ⌘Z zet alles in één keer terug.

### Veel labels tegelijk bewerken

**Label → Labels bewerken…** (⌘E, ook in het rechtsklikmenu van de bibliotheek) toont al je labels in één tabel, met de naam, lade-ID, categorie, de drie regels en de grootte en positie van het pictogram en de QR-code. Dubbelklik een cel of begin gewoon te typen om hem te wijzigen. Selecteer je meerdere rijen (Shift- of ⌘-klik) en typ je een waarde, dan krijgen alle geselecteerde labels die. Zo zet je in één keer tien labels in een andere categorie. Wil je alle pictogrammen klein, klik dan op de kolomkop *Pictogramgrootte* (dat selecteert de hele kolom), druk op Enter en kies **Klein**; voor de QR-code werkt de kolom *QR-grootte* net zo. De plaats (bijvoorbeeld *Rechts midden*) stel je op dezelfde manier in met de kolommen *Pictogrampositie* en *QR-positie*. Gewijzigde cellen worden blauw, het zoekveld bovenin beperkt de lijst en pas met **Toepassen** verandert er iets. ⌘Z zet alles in één keer terug.

Het pictogram is op elk label met dezelfde *Grootte* even groot, zodat een ladekast er rustig uitziet. Het wordt nooit kleiner voor de tekst: past een regel niet, dan wordt de tekst kleiner en zo nodig ingekort met "…". Kies dan *Klein* of *Middel*, of kort de tekst in. Alleen naast een streepjescode onder de tekst, of onder een QR-code in één kolom, is er minder hoogte en kan het pictogram kleiner uitvallen.

Bij de eerste start staan er 23 voorbeeldlabels voor Raaco-laden met elektronicaonderdelen in. Die kun je gewoon aanpassen of verwijderen.

## Labeloverzicht

De knop **Overzicht** in de werkbalk (of *Weergave → Labeloverzicht*, ⇧⌘O) toont al je labels tegelijk, zoals ze geprint worden, gegroepeerd per categorie met de naam en lade-ID eronder. Kleine categorieën staan naast elkaar, zodat je veel laden in één oogopslag ziet.

![Het labeloverzicht](../img/nl/label-overview.png)

- **Klik** op een label om het in het hoofdvenster te openen. Dat werkt ook als een zoekopdracht of categoriefilter het in de bibliotheek verbergt.
- **Zoeken** bovenin beperkt het overzicht; de schuif ernaast maakt de etiketjes groter of kleiner.
- **Opslaan als PDF** maakt A4-pagina's met de labels op ware grootte, handig om af te drukken en bij je ladekast te hangen. **Opslaan als PNG** maakt één lange afbeelding. Beide nemen alleen de labels mee die je op dat moment ziet.

Het overzicht toont de opgeslagen versie van elk label en werkt zichzelf bij als je opslaat, importeert of labels toevoegt.

## Inhoud per bakje

Na het printen wil je weten wat er in elk bakje moet. De knop **Inhoud** in de werkbalk (of *Weergave → Inhoud*, ⇧⌘I, of *Afdrukken → Inhoud per bakje…*) toont per bakje een kaartje met de lade-ID groot, het etiket, de naam, de **specificaties** en de **notities**. Een webadres in de notities wordt een ↗ achter de regel erboven, zodat lange links het overzicht niet vullen.

![Inhoud per bakje](../img/nl/contents-per-tray.png)

- **Toon** kiest welke labels je ziet: *Laatst geprint* (de labels van je laatste afdrukopdracht, ook na een herstart uit de afdrukgeschiedenis), *Selectie*, de *Categorie* van het open label of *Alle labels*. Het venster opent met *Laatst geprint* als je al iets geprint hebt, anders met je selectie (of alles). Print je terwijl het venster open is, dan springt het naar de nieuwe opdracht.
- **Zoeken** zoekt ook in specificaties en notities, bijvoorbeeld op een SKU.
- **Klik** op een kaartje om het label te openen; **↗** opent de webpagina. De schuif maakt de kaartjes groter of kleiner.
- **Afdrukken…** en **Opslaan als PDF…** maken A4-pagina's met twee bakjes naast elkaar, om mee te nemen naar de ladekast.

## Importeren, exporteren en back-up

Alles staat in het menu **Bestand**; importeren en exporteren hebben elk een eigen submenu.

| Wat | Waarvoor |
|---|---|
| Importeren/Exporteren → Bibliotheek (JSON) | Volledige labels uitwisselen tussen computers. Bij importeren kies je samenvoegen of vervangen. |
| Importeren/Exporteren → Labels (CSV) | Labels maken of bijwerken in Excel, Numbers of Google Sheets. Het formaat staat [hieronder](#csv-formaat). |
| Exporteren → Selectie als PNG of PDF, Huidig label als SVG | Een afbeelding van het etiket, bijvoorbeeld om te delen of op een andere printer te gebruiken. PDF is op ware grootte. |
| Back-up maken / herstellen | Eén zip-bestand met bibliotheek en instellingen. |
| Datamap openen | De map waar Etiknivo alles bewaart. |

Etiknivo bewaart alles lokaal op je eigen computer. Bij elke keer opslaan blijft de vorige versie bewaard als `library.json.bak`.

### Waar je gegevens staan

| Wat | Bestand |
|---|---|
| Bibliotheek | `library.json` (+ `library.json.bak`) in de datamap |
| Instellingen en kalibratie | `settings.json` in de datamap |
| Afdrukgeschiedenis | `print_history.json` in de datamap |
| Logs | `app.log` en `print.log` in de logmap |

| Systeem | Datamap | Logmap |
|---|---|---|
| macOS | `~/Library/Application Support/Etiknivo` | `~/Library/Logs/Etiknivo` |
| Windows | `%LOCALAPPDATA%\Etiknivo` | `%LOCALAPPDATA%\Etiknivo\Logs` |
| Linux | `~/.local/share/Etiknivo` | `~/.local/state/Etiknivo/log` |

Via **Bestand → Datamap openen** en **Help → Logmap openen** kom je er snel.

### CSV-formaat

Scheidingsteken `,` of `;` wordt automatisch herkend, UTF-8 of Windows-1252. Alleen `main` is verplicht:

```csv
tray_id,category,main,spec,notes,layout
B01,Weerstand,1 kΩ,¼ W,in doos 2,
B02,Condensator,10 µF,Elektrolytisch · 25 V,,
,,Alleen een naam,,,single
```

De kolomnamen zijn in beide talen dezelfde, zodat een export uit de Engelse app ook in de Nederlandse in te lezen is en andersom. Nederlandse kolomnamen werken ook (`lade`, `categorie`, `hoofdtekst`, `specificatie`, `notities`). Optionele kolommen: `top` (afwijkende bovenregel), `name`, `layout` (`single`, `main_spec`, `category_main_spec`, `custom`), `lines` (welke regels zichtbaar zijn: boven, hoofd, onder als drie cijfers, bijvoorbeeld `011`; Nederlandse naam `regels`), `specs` (`Spanning=50 V; Tolerantie=10%`).

Staat er in een specificatie zelf een `;`, `=` of `\`, zet er dan een `\` voor: `Pinnen=1\;2\;3` wordt *Pinnen* met de waarde *1;2;3*. Een export doet dit vanzelf, zodat je een geëxporteerd bestand zonder verlies weer kunt inlezen.

## Taal en thema

- **Weergave → Taal / Language**: Nederlands, English, of de taal van je systeem. Herstart de app om te wisselen.
- **Weergave → Thema**: Systeem (licht of donker, zoals je systeem), Licht, Donker, Papier (warm crème), Nacht (puur zwart, fijn op OLED-schermen) of Hoog contrast.
- **Weergave → Accentkleur**: de kleur van knoppen, selecties en vinkjes: Blauw, Groen, Oranje of Paars. *Standaard* gebruikt de eigen kleur van het thema.
- **Weergave → Hulplijnen** toont of verbergt de marges in het ontwerpvoorbeeld.

## Nieuwe versies

**Help → Zoeken naar updates…** kijkt op GitHub of er een nieuwere versie van Etiknivo is. Is die er, dan kun je de downloadpagina openen; Etiknivo downloadt of installeert zelf niets. Zet je **Help → Bij opstarten naar updates zoeken** aan, dan kijkt de app hooguit één keer per dag bij het starten, en meldt alleen iets als er een nieuwe versie is. Standaard staat dit uit.

## Problemen oplossen

**De printer wordt niet gevonden.** Controleer of de printer aan staat en niet al met je telefoon verbonden is; een Bluetooth-printer praat meestal maar met één apparaat tegelijk. Kijk in Systeeminstellingen → Privacy en beveiliging → Bluetooth of Etiknivo (of je terminal) toegang heeft. Zet even *Alleen labelprinters tonen* uit om te zien of de printer überhaupt zichtbaar is. Op Windows en Linux: zie [Installeren per systeem](ontwikkelen.md#installeren-per-systeem).

**De verbinding valt weg.** Klik **Verbinden** opnieuw (of **Printer → Verbinden met laatste printer**); een onderbroken wachtrij hervat je met **Opnieuw proberen**. Zet je de printer uit en aan, verbind dan opnieuw.

**De bibliotheek is gemaakt met een nieuwere versie.** Open je een bibliotheek die met een nieuwere Etiknivo is opgeslagen, dan meldt de app dat. Bij de eerste keer opslaan wordt het originele bestand eerst bewaard als `library.schema-N.json` in de datamap, zodat je niets kwijtraakt.

**Er verschijnt "Onverwachte fout".** De fout staat met alle details in het log (**Help → Log tonen**). Stuur dat mee als je een probleem meldt.

**Hebreeuwse of Arabische tekst staat verkeerd om.** Tekst van rechts naar links wordt van links naar rechts getekend, zonder verbonden letters. De app waarschuwt hiervoor bij *Let op*.

**De afdruk staat scheef of te ver naar één kant.** Zie [Kalibreren](#kalibreren).

**Tekst is te vaag of te vet.** Probeer een andere printdichtheid, of pas de zwartdrempel aan in de kalibratie-instellingen. Kies voor kleine tekst een groter of vet lettertype.

**Er staat "Tekst valt buiten het printbare gebied".** Maak de tekst korter of kleiner, of zet *Tekst automatisch passend maken* aan.

**Iets anders gaat mis.** Open **Help → Log tonen** (⌘L). Met het filter *Waarschuwingen en fouten* zie je alleen waarschuwingen en fouten. **Kopiëren** zet de zichtbare regels op het klembord, zodat je ze kunt doorsturen. Via **Help → Over Etiknivo** kopieer je ook de systeeminformatie.

## Sneltoetsen

Op Windows en Linux gebruik je Ctrl in plaats van ⌘.

| Toets | Actie |
|---|---|
| ⌘N | Nieuw label |
| ⌘S | Label opslaan |
| ⌘D | Dupliceren |
| F2 | Hernoemen |
| ⌘Z / ⇧⌘Z | Ongedaan maken / opnieuw |
| ⌘P | Huidig label afdrukken |
| ⇧⌘P | Selectie afdrukken |
| ⇧⌘O | Labeloverzicht |
| ⇧⌘I | Inhoud per bakje |
| ⌘L | Log tonen |
| ⌘Q | Afsluiten |
