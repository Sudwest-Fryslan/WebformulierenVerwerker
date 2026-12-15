# CAReL: formulierberichten door de integratie (stap C)

Deze map hoort bij stap C uit `docs/werkwijze_integraties.md`: de integratie volgens het geldende
contract (`docs/carel/geldend_contract_leerlingenvervoer.md`, v1.7). Issue #142.

## Wat er in staat

| Bestand | Wat |
|---|---|
| `formulier_A.xml` … `formulier_E.xml` | Het formulierbericht per scenario, leesbaar. Zo levert het webformulier de aanvraag aan de integratie. |
| `opslaan_A.xml` … `opslaan_E.xml` | Het SOAP-verzoek `opslaanAanvraagNatuurlijkPersoon` met het formulierbericht als base64. Hetzelfde staat als teststap in SoapUI. |
| `maak_invoerberichten.py` | Maakt beide soorten bestanden opnieuw aan. |
| `vergelijk_met_contract.py` | Vergelijkt wat de integratie naar CAReL stuurde met de goedgekeurde directe berichten. |

## Hoe de berichten tot stand komen

De directe teststappen 03a–03e (testcase *Carel Endpoint TestCase*) volgen het contract en komen
goed binnen bij CAReL-acceptatie (bevestigd 14 dec. 2026). `maak_invoerberichten.py` rekent per
scenario terug welk formulierbericht de integratie moet krijgen om precies dat bericht op te leveren.

De opbouw volgt het formulier zoals de formulierbouwer het aanlevert: een testcapture van 8 sep. 2026
(Passthrough-stylesheet 1.1), met `FORMULIER / ELEMENTEN / form / answers` en daaronder de
formulierstappen. Alleen de stappen en velden die de mapping leest staan erin. Er staan geen echte
persoonsgegevens in.

Na een wijziging in 03a–03e: `python e2e/carel-invoer/maak_invoerberichten.py` opnieuw draaien en de
teststappen in de testcase *Carel Integratie TestCase (contract 1.7)* bijwerken.

## Lokaal testen

1. Integratie starten: `docker compose -f compose.frank.dev.yaml up -d --build` (poort 8080, of `PORT`
   uit `.env`).
2. Stubs voor OpenZaakBrug (7772) en CAReL (7771) starten. Twee mogelijkheden:
   - **SoapUI:** in het project de mocks `ZdsVrijeBerichten-Mock` en `ZdsOntvangAsynchroon-Mock` starten.
   - **Python:** `python e2e/stubs/lokale_stubs.py`. Die schrijft elk ontvangen bericht weg in
     `stub_7771.log` en `stub_7772.log`.
3. In SoapUI de testcase **Carel Integratie TestCase (contract 1.7)** draaien. De property `Endpoint` van
   de testcase staat op `http://localhost:8080/`; pas die aan als de integratie op een andere poort draait.
   Elke stap moet een zaakidentificatie terugkrijgen, zonder SOAP-fout.
4. Inhoud controleren (met de Python-stubs):
   `python e2e/carel-invoer/vergelijk_met_contract.py stub_7771.log`.
   Per scenario moet er staan: *gelijk aan 03x*. Elk verschil wordt met pad, verwachte en gestuurde
   waarde getoond.

In Ladybug (Frank!Console) is per verzending te zien wat er binnenkwam en wat de deur uitging.

Uitkomst 15 dec. 2026: alle vijf scenario's veld voor veld gelijk aan 03a–03e. Als tegenproef gaf de
mapping van vóór deze wijziging in scenario E twintig verschillen: de tien tijdvelden die sinds v1.7
niet meer meegaan.

## Wat nog met de formulierbouwer moet worden afgestemd

De mapping leest de velden zoals het formulier ze aanlevert. Voor drie onderdelen is dat nog niet met een
echte capture bevestigd:

1. **Eigen bijdrage.** In de capture van 8 sep. 2026 ontbreekt de stap
   `fleerlingenvervoerv3eigenbijdrage`. Daardoor blijven `eigenbijdrage_verzamelinkomen_vorig_jaar` en
   `eigenbijdrage_upload_belastingaangifte` leeg. Het formulier van juli leverde
   `newyear/hetverzamelinkomen` als "Minder dan / Meer dan € 33.700"; het contract vraagt Ja / Nee.
   Vraag: wordt de eigen bijdrage nog uitgevraagd, onder welke naam, en met welke waarden?
2. **Organisatie.** Het blok `fleerlingenvervoerv3gegevensorganisatie` (`bedrijfsnaam`, `voornamen`,
   `tussenvoegsel`, `achternaam`, `telefoonnummer`) is een aanname. Een aanvraag namens een organisatie
   is nog niet als capture gezien.
3. **Relatie tot leerling.** Het formulier van 8 sep. 2026 levert `relatietotleerling`; het formulier van
   juli spelde `realtietotleerling`. De mapping leest beide (#135).

Haal- en brengtijden, of Brengen/Ophalen per dag (#131), gaan sinds contract v1.7 niet meer naar CAReL.
Wat het formulier daarover aanlevert, laat de mapping liggen. Daar hoeft voor de integratie niets aan te
gebeuren.
