# Werkwijze: hoe we koppelingen bouwen

Deze werkwijze geldt voor alle koppelingen in dit project (CAReL, Corsa, ZAC) en is algemeen genoeg
voor integratiewerk daarbuiten. Ze is ontstaan uit de CAReL-leerlingenvervoerkoppeling, waar de omgekeerde
volgorde — eerst bouwen, dan pas afspreken — herhaaldelijk tot herwerk leidde.

## Het uitgangspunt: het contract is de basis

Het **veldencontract** is de bron van waarheid. Niet de mapping-XSLT, niet een scopedocument, niet een
mailwisseling. Voor de CAReL-koppeling is dat `docs/carel/veldencontract_leerlingenvervoer.md`.

- Bij elke vraag over een veld ("moet X erin?", "is Y al opgelost?") beantwoord je die **eerst uit het
  contract**, en pas daarna kijk je wat de code doet.
- Lopen code en contract uit elkaar, dan is het contract leidend en is de code fout — niet andersom.
- Code die toevallig al iets doet, maakt een punt niet "afgesproken". Zolang een afspraak niet met de
  betrokken partij is bevestigd, staat ze in de documentatie als **voorstel/aanname**, expliciet zo
  gemarkeerd.
- **De integratie stuurt alleen door wat het contract kent, op de manier die het contract voorschrijft.**
  Dat het bronsysteem een gegeven aanlevert, is geen reden om het door te sturen; dat een gegeven ook
  ergens anders in het bericht staat, is een reden om het juist níét nog eens los mee te sturen. Wat niet
  in het contract staat, gaat niet mee — hoogstens wordt het een aandachtspunt.

## De stappen

Eerst de afspraak, dan een integratie die aantoonbaar werkt, en pas daarna het bronsysteem. Zo bouwt het
bronsysteem één keer, tegen een afspraak die al bewezen werkt.

**1. Contract helder krijgen.** Leg de veldnamen, hun betekenis en wat verplicht is vast in het
contractdocument. Dit gebeurt samen met de ontvangende partij (voor CAReL: de leverancier), want zij
moeten er iets mee kunnen. Leg daarbij ook vast welke bronvelden het bronsysteem aanlevert, zodat de
integratie daartegen gebouwd kan worden.

**2. Contract definitief maken.** Via een pull request op het contract, met een nieuwe regel in de
versiegeschiedenis. Pas dan ligt de afspraak vast.

**3. Testberichten bijwerken.** Zet de velden in echte voorbeeldberichten in het SoapUI-project
(`e2e/webformulierenverwerker-soapui-project.xml`): zowel de berichten naar de ontvangende partij als de
aanvragen zoals het bronsysteem ze volgens het contract gaat aanleveren. Zonder voorbeeldbericht is het
contract niet toetsbaar — een veld dat alleen beschreven staat, bestaat in de praktijk nog niet.

**4. Integratie aanpassen.** De mapping (XSLT) vertaalt de aanvraag naar het bericht dat het contract
vastlegt.

**5. Testen tot alles op groen staat.** Testberichten door de integratie naar de acceptatieomgeving van de
ontvanger (testladder trap 1 en 2). De ontvangende partij bevestigt per zaak dat alles goed binnenkomt.

**6. Review en release.** WeAreFrank keurt de pull request met de aangepaste integratie goed en er komt
een nieuwe versie (zie de releasestraat hieronder).

**7. Uitrollen naar SWF-acceptatie.** Die versie wordt op onze acceptatieomgeving gezet.

**8. Testen op SWF-acceptatie.** Testberichten naar de integratie op acceptatie sturen en controleren dat
ze goed bij de ontvanger aankomen (trap 3).

**9. Pas dan het bronsysteem laten aanpassen.** Nu vraag je het bronsysteem (voor CAReL: het Atabix-
webformulier) om precies volgens het contract aan te leveren. Daarvoor hoeft niemand eerder iets te
bouwen: het formulier wordt pas aangepast als de rest van de keten aantoonbaar werkt.

**10. Ketentest met het echte formulier.** Een aanvraag uit het aangepaste testformulier gaat door de hele
keten tot bij de ontvanger (trap 4).

**11. Productie.** Formulier en integratie gaan samen live.

## Bij een fout: terug de keten in

Gaat er iets mis, dan zoek je **waar in de keten de aanpassing thuishoort**. Een mismatch is niet
automatisch een integratieprobleem:

| Symptoom | Hoort thuis bij |
|---|---|
| Veld ontbreekt of heet anders dan afgesproken | stap 1–2, contract |
| Ontvanger kan het veld niet uitproberen | stap 3, testbericht |
| Bron en contract kloppen, vertaling niet | stap 4, integratie |
| Bronsysteem levert het gegeven niet (of samengevoegd) | stap 9, formulier |

De integratie is de laatste plek waar je repareert, niet de eerste. Anders compenseert de mapping
aannames die verderop in de keten thuishoren, en verdwijnt de afspraak uit het zicht.

## De kringloop: aandachtspunten → aanbevelingen → contract

Bouwen en testen levert voortdurend signalen op die niet in de huidige afspraak passen: een veldnaam die
afwijkt, een gegeven dat het bronsysteem wel heeft maar het contract niet kent, invoer die niet netjes
binnenkomt. Die verdwijnen niet in de mapping en ook niet in iemands hoofd — ze krijgen een vaste plek:

1. **Aandachtspunt** — vastgelegd in een genummerde lijst bij het contract (voor CAReL: sectie
   "Aandachtspunten webformulier"), met herkomst en beoogd vervolg. Verzamelen kost niets en blokkeert
   niets.
2. **Aanbeveling** — periodiek maak je van die punten concrete voorstellen aan de partij die erover gaat
   (formulierbeheerder, leverancier).
3. **Contract bijstellen** — komt er een besluit uit, dan gaat dat eerst het contract in, niet meteen de
   code.
4. **Keten opnieuw** — daarna volgen testberichten, integratie en pas dan het bronsysteem, in die
   volgorde.

Zo blijft de afspraak sturend en wordt de integratie geen verzamelplaats van uitzonderingen. Een
afwijking die om een goede reden blijft bestaan, hoort thuis in het contract als expliciete keuze — niet
als stille compensatie in de XSLT. Tot een bijstelling rond is mag de integratie een afwijking tijdelijk
opvangen, zodat het bouwen doorloopt; dat is een overbrugging, geen eindstation.

## Het proces is iteratief

Contract, testberichten en integratie wachten niet op het bronsysteem. We stellen het contract vast,
sturen testberichten en maken de integratie groen; blijkt daaruit dat het webformulier iets moet toevoegen
of splitsen, dan volgt die aanpassing daarna. Omgekeerd: zolang het contract niet definitief is, hoeft het
bronsysteem niets te doen. Zo stuurt de afspraak het bouwwerk aan, in plaats van andersom.

## Naamgeving: volg de standaard van het domein

Veldnamen volgen de vaktermen van het domein, niet het spraakgebruik van het formulier. Voor adressen is
dat de **BAG**: `openbare_ruimte_naam` (niet "straat"), `huisnummer`, `huisletter`,
`huisnummertoevoeging`, `postcode`, `woonplaats` — dezelfde termen die de StUF/BG-structuur al gebruikt
(`gor.openbareRuimteNaam`, `aoa.huisnummer`, `wpl.woonplaatsNaam`, …).

Dat kan betekenen dat een bestaand veld hernoemd moet worden. Eén consistente naamgeving over alle
adressen heen is dat waard: de ontvangende partij zoekt adressen zelf op in de BAG, en herkent de
onderdelen dan zonder vertaalslag.

Dezelfde regel geldt aan de **bronkant**, maar dan als verzoek. Het bronsysteem mag zijn velden zelf een
naam geven, en wijkt die af, dan vangt de integratie dat op — daar hoeft niemand op te wachten. Maar we
leggen het gewenste patroon wel vast en vragen erom, omdat elke afwijking een vertaalslag is die stilletjes
fout kan gaan. Houdt het bronsysteem zich er niet aan, dan vragen we alsnog om aanpassing. Documenteer
daarom altijd, naast de contractvelden, **welk bronveld waar vandaan komt** — zie het veldencontract,
sectie "Bronveldnamen Atabix".

## Omgevingen en begrippen

Er zijn veel dingen die "test" heten en dat leidt tot misverstanden. We gebruiken daarom **acceptatie**
voor de omgeving waarop we vóór productie de keten beproeven, en houden de naamgeving per partij uit
elkaar:

| Wat | Waar | Waarvoor |
|---|---|---|
| **VDI-ontwikkelmachine** | binnen het SWF-netwerk | De enige plek van waaruit we CAReL-acceptatie kunnen bereiken. Hier draaien SoapUI én een lokale integratie |
| **Ontwikkellaptop / WeAreFrank intern** | buiten het SWF-netwerk | Het echte bouwwerk: code, XSLT, configuratie. Geen verbinding met CAReL |
| **CAReL-acceptatie** | `https://testtsjinstbus.sudwestfryslan.nl/CARELLG/stuf-zkn/sudwestfryslan` | Ontvangende kant, beheerd door Eljakim |
| **SWF-acceptatie** | interne SWF-omgeving | Draait de gepubliceerde Docker-image; hier testen we de hele keten |
| **Kodison/Atabix-acceptatie** | Atabix | Het webformulier waar de aanvraag begint |
| **Productie** | — | Pas aan de beurt als acceptatie volledig goed gaat |

De endpoints staan op twee plekken, en dat is een valkuil: de SoapUI-projectproperty
`CarelZdsOntvangAsynchroonEndpoint` wijst naar CAReL-acceptatie, maar
`DeploymentSpecifics.properties` van de applicatie wijst standaard naar een **lokale mock**
(`host.docker.internal:7771`). Wie de integratie op de VDI echt naar CAReL wil laten sturen, moet die
property overschrijven — anders test je tegen de mock en lijkt alles te werken.

---

## De testladder

Vier trappen, in deze volgorde. Elke trap voegt precies één onbekende toe, zodat een fout altijd
toewijsbaar is aan wat er nieuw bij kwam.

### Trap 1 — SoapUI rechtstreeks naar CAReL-acceptatie

Vanaf de VDI-ontwikkelmachine, met de testberichten uit
`e2e/webformulierenverwerker-soapui-project.xml`. De integratie doet niet mee.

Dit toetst het **contract**: accepteert CAReL de berichtstructuur en de veldnamen? Een `Bv03Bericht` met
matchend `crossRefnummer` betekent goedgekeurd; een SOAP Fault wijst op het contract, niet op onze code.
Zo is op 24 juli zaak 1900881353 beproefd.

### Trap 2 — SoapUI naar de integratie op de VDI, die doorstuurt naar CAReL-acceptatie

Integratie én SoapUI draaien op de VDI (`docker compose -f compose.frank.dev.yaml up`). Nieuwe onbekende:
**onze mapping**. Het contract is in trap 1 al goedgekeurd, dus wat hier misgaat komt van de vertaling.

Vergeet de CAReL-URL in `DeploymentSpecifics.properties` niet om te zetten van de mock naar
CAReL-acceptatie. Ladybug (in de Frank!Console) laat zien wat er werkelijk de deur uit ging.

Kan CAReL-acceptatie niet bereikt worden vanaf de machine waar de integratie draait, test de mapping dan
eerst lokaal tegen de stubs. Daarvoor zijn de formulierberichten en het vergelijkscript in
`e2e/carel-invoer/` (zie de README daar): elk formulierbericht moet hetzelfde bericht opleveren als de
directe teststap uit trap 1.

### Trap 3 — SoapUI naar de integratie op SWF-acceptatie

Kan pas ná de releasestraat hieronder, want hiervoor moet de nieuwe versie gedeployed zijn. Dezelfde
testberichten, maar nu naar de integratie op SWF-acceptatie, die doorstuurt naar CAReL-acceptatie. Nieuwe
onbekenden: de echte omgeving, echte netwerkpaden, echte credentials.

### Trap 4 — het aangepaste formulier door de hele keten

Pas nu wordt het webformulier aangepast (stap 9). Daarna de hele keten:
**Kodison-acceptatie → integratie op SWF-acceptatie → CAReL-acceptatie**. Nieuwe onbekende: **de echte
invoer**.

Dit is de invoer die in juli en september de meeste fouten opleverde — hernoemde secties, ontbrekende
velden, een afwijkende structuur. Gaat het mis, speel de aanvraag-XML uit het formulier dan eerst via
SoapUI door de integratie, zodat je ziet of het aan het formulier of aan de mapping ligt. Een aanvraag met
een onverwachte structuur hoort een leesbare fout op te leveren, geen leeg bericht.

### Daarna pas productie

Alleen als trap 4 volledig goed gaat. Formulier en integratie gaan samen live: zelfde route, zelfde
image, andere omgeving.

---

## Voordat je een pull request opent

Trap 1 en 2 tonen aan dat de koppeling **functioneel** klopt. Deze controles tonen aan dat de
wijziging **bouwbaar** is. Ze kosten samen een paar minuten en voorkomen dat de reviewer of de
build-pipeline een fout vindt die je zelf had kunnen zien. Loop ze in deze volgorde af.

Voor de eerste twee is Saxon nodig — dezelfde XSLT-processor die het Frank!Framework gebruikt. Download
Saxon-HE plus `xmlresolver.jar` en `xmlresolver-data.jar`, en zet ze samen op het classpath (Saxon 12
start niet zonder de resolver).

### 1. Draait de mapping op echte formulierdata?

```bash
java -cp "<saxon>/Saxon-HE-12.5.jar;<saxon>/xmlresolver.jar;<saxon>/xmlresolver-data.jar"   net.sf.saxon.Transform   -s:<echte-capture>.xml   -xsl:src/main/configurations/WebformulierenVerwerker/xsl/OpslaanAanvraagLeerlingenVervoerNatuurlijkPersoon/creeerZaak_Lk01_mapping.xsl   randomuuid=test zaakid=1900999999 stuf_zender_organisatie=1900   stuf_zender_applicatie=WFK stuf_zender_gebruiker=G   stuf_ontvanger_organisatie=1900 stuf_ontvanger_applicatie=CAREL
```

Gebruik een **echte capture**, geen zelfgemaakt bestand — juist de afwijkingen in echte data leggen
fouten bloot. Controleer daarna niet alleen of het draait, maar of er velden **leeg** terugkomen:

```bash
grep -oE '<StUF:extraElement naam="[^"]+"/>' uitvoer.xml
```

Een leeg veld is geen detail. In september kwamen er zo zeventien leeg terug omdat een formuliersectie
was hernoemd — de transformatie draaide zonder klagen. Elk leeg veld moet je kunnen verklaren.

### 2. Compileren alle XSLT's?

```bash
for x in $(find src/main/configurations -name "*.xsl"); do
  java -cp "<saxon-classpath>" net.sf.saxon.Transform -xsl:"$x" -it:nonexistent 2>&1     | grep -E "Static error|XPST|XTSE" && echo "FOUT in $x"
done
```

Vangt typefouten in XPath en verkeerde parametertypes die je anders pas in de draaiende applicatie ziet.

### 3. Is alle XML welgevormd?

Configuratiebestanden, WSDL's en het SoapUI-project. Dat laatste is een groot bestand dat vaak met
scripts bewerkt wordt, dus juist daar loont de controle:

```bash
python -c "import xml.dom.minidom, glob; [xml.dom.minidom.parse(f) for f in
  glob.glob('src/main/configurations/**/*.xml', recursive=True) +
  glob.glob('src/main/configurations/**/*.wsdl', recursive=True) +
  glob.glob('e2e/*.xml')]; print('alles welgevormd')"
```

### 4. Lopen contract, mapping en testberichten gelijk?

De veldenset in het veldencontract, in de mapping en in elk CAReL-testbericht hoort identiek te zijn.
Vergelijk ze scriptmatig in plaats van met het oog: haal de `extraElement naam="..."`-waarden uit de
XSLT, uit elk testbericht en uit het contract, en verschil de verzamelingen. Een veld dat in de mapping
zit maar niet in het contract betekent dat de integratie iets stuurt wat niemand heeft afgesproken.

### 5. Werkt de JAR-stap uit de release-job?

Dezelfde regel die de pipeline draait:

```bash
jar cvf /tmp/WebformulierenVerwerker.jar -C src/main/configurations WebformulierenVerwerker
```

### 6. Draait de integratie, en komt er een compleet bericht uit?

Bouwen alleen zegt weinig. Start hem en stuur er berichten doorheen:

```bash
docker compose -f compose.frank.dev.yaml up -d --build
curl -s http://localhost:8080/iaf/api/server/health          # {"status":"OK"}
curl -s http://localhost:8080/iaf/api/adapters               # alle adapters "started"
```

De keten roept OpenZaakBrug en CAReL aan. Die zijn lokaal niet bereikbaar, dus zet er stubs voor neer:

```bash
python e2e/stubs/lokale_stubs.py
```

Stuur daarna een `opslaanAanvraagNatuurlijkPersoon` uit het SoapUI-project naar
`http://localhost:8080/services/WebformulierenVerwerker` en kijk in `stub_7771.log` wat de integratie
werkelijk naar CAReL stuurde. Herhaal met een kapot bericht — verminkte structuur, leeg verplicht veld —
en controleer of de foutmelding **leesbaar** terugkomt en niet als regelnummer.

Let op: `docker compose restart` laadt je wijziging niet; de configuratie zit in de image gebakken.
Gebruik `up -d --build --force-recreate`, of `--watch` voor hot-reload.

Deze stap vereist een draaiende Docker-daemon en kan dus niet overal. Kun je het niet draaien, **zeg dat
dan** in de pull request in plaats van het stilzwijgend over te slaan. Het loont: bij het schrijven van
deze sectie kwamen hier twee fouten boven die de losse XSLT-test niet had gevonden — een pad dat meer dan
een knoop opleverde, en foutmeldingen waarvan de tekst de aanroeper nooit bereikte.

**Test met meer dan een bericht.** Beide fouten hierboven bleven verborgen omdat de eerste test toevallig
een payload gebruikte waarin het probleem niet voorkwam.

### 7. Staan er geen persoonsgegevens in de diff?

Deze repo is publiek.

```bash
git diff main...HEAD | grep -E '^\+' | grep -ioE "[a-z0-9._%-]+@[a-z0-9.-]+\.[a-z]{2,}" | sort -u
git diff --name-status main...HEAD | grep -E "^A" | grep -iE "\.eml|\.pdf"
```

Verwacht alleen de vaste fictieve testset. Ruwe formuliercaptures, e-mailexports en PDF-samenvattingen
horen hier niet in; die blijven intern gearchiveerd.

### 8. Levert je commit-geschiedenis de bedoelde versie op?

```bash
git log --format='%s' main..HEAD | sed 's/:.*//' | sort | uniq -c
```

Zit er geen `feat:` of `fix:` tussen en alleen `chore:`, dan komt er **geen release** en dus geen image om
te deployen. Zie de versietabel hieronder.

---

## Van pull request naar acceptatieomgeving

Gaan trap 1 en 2 goed, dan pas een pull request. Deze stappen zijn afgesproken met WeAreFrank
(mailwisseling "Benodigde acties", 14-20 augustus 2026).

1. **Pull request op `main`.** De build draait al bij een PR, maar publiceert nog niets. De pull request
   is een *voorstel* voor wijziging, niet de wijziging zelf.
2. **WeAreFrank reviewt, plaatst opmerkingen en keurt goed.** Zij nemen de applicatie in beheer, dus zij
   beoordelen vóór installatie of de wijziging technisch correct en beheerbaar is. De doorlooptijd hangt
   af van de omvang van de pull request; grote wijzigingen vragen vooraf afstemming. Houd de pull request
   daarom klein en de toelichting concreet — dat scheelt doorlooptijd en maakt de review gerichter.
3. **Merge naar `main`.** Dat is de trigger; niets ervóór publiceert.
4. **GitHub Actions** (`.github/workflows/ci-build.yml`) bepaalt de versie, bouwt de Docker-image, maakt
   een GitHub-release met de configuratie-JAR en publiceert de image op Docker Hub als
   `wearefrank/webformulierenverwerker:<versie>`, met tags voor de volledige versie, `major.minor`,
   `major` en `latest`.
5. **De image ophalen op acceptatie**, met een expliciet versienummer — nooit `latest`, want dan weet je
   achteraf niet wat er draait:

   ```bash
   docker pull wearefrank/webformulierenverwerker:<nieuw-versienummer>
   ```

   Daarna wordt de applicatie met dat versienummer gestart.
6. **Trap 3** kan draaien: testberichten naar de integratie op acceptatie.
7. **Bronsysteem aanpassen en trap 4**: pas nu het webformulier, daarna de hele keten op acceptatie.
8. **Naar productie**, formulier en integratie samen, met dezelfde image en hetzelfde versienummer, als
   iedereen akkoord is.

### Wie deployt

**Nog open.** Zowel Gemeente SWF als WeAreFrank kan het deploymentcommando uitvoeren. Voert SWF het uit,
dan koppelt SWF terug aan WeAreFrank welke versie is geplaatst — anders weet de beheerpartij niet wat er
draait. Zolang dit niet is vastgelegd: spreek per keer af wie het doet en bevestig achteraf het
versienummer.

### Terugval

**Leg vóór elke deploy vast welke versie er op dat moment draait.** Gaat er iets mis, dan is dat de
terugvalpositie:

```bash
docker pull wearefrank/webformulierenverwerker:<vorig-versienummer>
```

Dat werkt alleen als het oude versienummer bekend is. Noteer het bij de deploy, niet achteraf.

---

## Versienummers: automatisch, niet handmatig

Het versienummer wordt **niet met de hand opgehoogd**. `semantic-release` leidt het af uit de
commit-berichten sinds de vorige release, en werkt `CHANGELOG.md`, `src/main/resources/BuildInfo.properties`
en `publiccode.yaml` zelf bij. Die bestanden zelf aanpassen levert alleen een merge-conflict op.

| Commit-type | Ophoging |
|---|---|
| `BREAKING CHANGE` in de footer | major |
| `feat:` | minor |
| `fix:`, `perf:`, `revert:`, `docs:`, `style:`, `refactor:`, `test:`, `build:`, `ci:` | patch |
| `chore:` | geen release |

Het gevolg: **hoe je je commit-bericht schrijft, bepaalt het versienummer.** Een mappingwijziging als
`chore:` labelen betekent geen nieuwe image, en dus niets om te deployen.

---

## Waarom zo

- De ontvangende partij kan pas meedenken als er een concreet bericht ligt, niet bij een beschrijving.
- Het bronsysteem hoeft maar één keer te bouwen, tegen een vastgelegde afspraak en een integratie die
  aantoonbaar werkt.
- Bij een storing is meteen duidelijk wie aan zet is, omdat elke stap een eigen eigenaar heeft.
- De integratie blijft een vertaling, geen verzameling stille aannames.
