# -*- coding: utf-8 -*-
"""Maakt de formulierberichten (invoer van de integratie) voor CAReL-scenario's A-E.

Uitgangspunt: de directe testberichten 03a-03e in het SoapUI-project. Die gaan
rechtstreeks naar CAReL, volgen contract v1.7 en zijn door de leverancier als goed
ontvangen bevestigd (14 dec. 2026). Dit script rekent per scenario terug welk
formulierbericht de integratie moet krijgen om precies dat bericht op te leveren.

De opbouw van het formulierbericht volgt het formulier zoals de formulierbouwer het
aanlevert (testcapture 8 sep. 2026, Passthrough-stylesheet 1.1): FORMULIER /
ELEMENTEN / form / answers met daaronder de formulierstappen. Alleen de stappen en
velden die de mapping leest staan erin, plus globals met kenmerk en BSN. Er staan
geen echte persoonsgegevens in.

Gebruik:
    python e2e/carel-invoer/maak_invoerberichten.py

Schrijft per scenario formulier_<X>.xml (leesbaar) en opslaan_<X>.xml (het
SOAP-verzoek opslaanAanvraagNatuurlijkPersoon met base64-aanvraagxmldata) in deze map.
"""
import base64
import os
import re
import sys
from xml.sax.saxutils import escape

HIER = os.path.dirname(os.path.abspath(__file__))
PROJECT = os.path.join(HIER, '..', 'webformulierenverwerker-soapui-project.xml')

SCENARIO_STAPPEN = {
    'A': '03a-zds-creeerZaak_Lk01-Voorbeeld-A-basisscenario',
    'B': '03b-zds-creeerZaak_Lk01-Voorbeeld-B-so-eigen-adres',
    'C': '03c-zds-creeerZaak_Lk01-Voorbeeld-C-organisatie',
    'D': '03d-zds-creeerZaak_Lk01-Voorbeeld-D-geen-vervoer',
    'E': '03e-zds-creeerZaak_Lk01-Voorbeeld-E-asymmetrisch',
}

# Kleinste geldige PDF, als vervanger van de formulier-PDF.
PDF = (b"%PDF-1.4\n1 0 obj<</Type/Catalog/Pages 2 0 R>>endobj\n"
       b"2 0 obj<</Type/Pages/Kids[3 0 R]/Count 1>>endobj\n"
       b"3 0 obj<</Type/Page/Parent 2 0 R/MediaBox[0 0 200 200]>>endobj\n"
       b"trailer<</Root 1 0 R>>\n%%EOF\n")

GESLACHT = {'M': 'Jongen', 'V': 'Meisje', 'O': 'Anders'}


def lees_stap(project, naam):
    m = re.search(r'<con:testStep [^>]*name="%s".*?<con:request>(?:<!\[CDATA\[)?(.*?)(?:\]\]>)?</con:request>'
                  % re.escape(naam), project, re.S)
    if not m:
        sys.exit('Teststap niet gevonden: ' + naam)
    return m.group(1)


def velden(bericht):
    extra = {}
    for m in re.finditer(r'<StUF:extraElement naam="([^"]+)"(?:/>|>(.*?)</StUF:extraElement>)', bericht, re.S):
        extra[m.group(1)] = (m.group(2) or '').strip()
    def bg(tag, blok):
        m = re.search(r'<BG:%s[^>]*>([^<]*)</BG:%s>' % (re.escape(tag), re.escape(tag)), blok)
        return m.group(1).strip() if m else ''
    leerling_blok = re.search(r'<ZKN:heeftBetrekkingOp.*?</ZKN:heeftBetrekkingOp>', bericht, re.S).group(0)
    aanvrager_blok = re.search(r'<ZKN:heeftAlsInitiator.*?</ZKN:heeftAlsInitiator>', bericht, re.S).group(0)
    leerling = {t: bg(t, leerling_blok) for t in (
        'inp.bsn', 'voornamen', 'voorvoegselGeslachtsnaam', 'geslachtsnaam', 'geboortedatum',
        'geslachtsaanduiding', 'aoa.postcode', 'aoa.huisnummer', 'aoa.huisletter',
        'aoa.huisnummertoevoeging', 'gor.openbareRuimteNaam', 'wpl.woonplaatsNaam')}
    kenmerk = re.search(r'<ZKN:kenmerk>\s*<ZKN:kenmerk>([^<]*)</ZKN:kenmerk>', bericht).group(1).strip()
    return extra, leerling, bg('inp.bsn', aanvrager_blok), kenmerk


def jjjjmmdd_naar_formulier(d):
    """20150312 -> 12-3-2015, zoals het formulier datums aanlevert."""
    return '%d-%d-%s' % (int(d[6:8]), int(d[4:6]), d[0:4])


def el(naam, waarde, inspring):
    return '%s<%s>%s</%s>' % (' ' * inspring, naam, escape(waarde), naam) if waarde != '' \
        else '%s<%s />' % (' ' * inspring, naam)


def formulier(extra, leerling, bsn_aanvrager, kenmerk):
    e = extra
    organisatie = e['aanvraag_namens_burger_of_organisatie'] == 'Organisatie'
    r = []
    a = r.append
    a('<?xml version="1.0" encoding="utf-8"?>')
    a('<FORMULIER>')
    a('  <!-- Gegenereerd door WebformulierenVerwerker_Passthrough.xml, versie 1.1 (22 juli 2026) - bron/beheer: https://github.com/Sudwest-Fryslan/WebformulierenVerwerker -->')
    a('  <FORMULIERID>Aanvraag Leerlingenvervoer</FORMULIERID>')
    a('  <DATUMVERZENDING>2026-12-15T10:00:00.0000000+01:00</DATUMVERZENDING>')
    a('  <ELEMENTEN>')
    a('    <form scenarioID="scLeerlingenVervoerV3" xml:lang="nl-nl">')
    a('      <answers>')
    a('        <globals>')
    a(el('kenmerkaanvraag', kenmerk, 10))
    a('          <schooljaar>%s</schooljaar>' % escape(e['aanvraag_schooljaar']))
    a('          <stuf>')
    a('            <inp>')
    a(el('bsn', bsn_aanvrager, 14))
    a('            </inp>')
    a('          </stuf>')
    a('        </globals>')
    a('        <fleerlingenvervoeraanvraagcheckv2>')
    a(el('leerlingverblijftswf', e['aanvraagcheck_woont_in_swf_op_schooldagen'], 10))
    a(el('dichtstbijzijndetoegankelijkeschool', e['aanvraagcheck_dichtstbijzijnde_toegankelijke_school'], 10))
    a(el('welkonderwijsvolgtleerling', e['aanvraagcheck_welk_onderwijs'], 10))
    a(el('welkeschoolkeuze', e['school_naam'], 10))
    a(el('reisafstandmeerdan6km', e['aanvraagcheck_enkele_reisafstand_meer_dan_6_km'], 10))
    a(el('leerlingkanzelfstandigreizen', e['aanvraagcheck_kan_zelfstandig_reizen'], 10))
    a(el('hoegaatdeleerlingnaarschool', e['aanvraagcheck_hoe_gaat_leerling_naar_school'], 10))
    a(el('leerlingenvervoeraanvragen', e['aanvraagcheck_wil_leerlingenvervoer_aanvragen'], 10))
    a(el('schooladres', e['school_openbare_ruimte_naam'], 10))
    a(el('schoolhuisnr', e['school_huisnummer'], 10))
    a(el('schoolhuisletter', e['school_huisletter'], 10))
    a(el('schoolhuistoevoeg', e['school_huisnummertoevoeging'], 10))
    a(el('schoolpostcode', e['school_postcode'], 10))
    a(el('schoolplaats', e['school_woonplaats'], 10))
    a('        </fleerlingenvervoeraanvraagcheckv2>')
    a('        <fleerlingenvervoerv3aanvraag>')
    a(el('welkschooljaar', e['aanvraag_schooljaar'], 10))
    a(el('ingangsdatum', jjjjmmdd_naar_formulier(e['aanvraag_vanaf_datum_gebruik_leerlingenvervoer']), 10))
    a(el('burgerbedrijf', e['aanvraag_namens_burger_of_organisatie'], 10))
    a('        </fleerlingenvervoerv3aanvraag>')
    a('        <fleerlingenvervoerv3gegevensburger>')
    a(el('telefoonnummer', '' if organisatie else e['aanvrager_telefoonnummer'], 10))
    a(el('emailadres', e['aanvrager_emailadres'], 10))
    a(el('welkeibannummer', e['iban_type'], 10))
    a(el('iban', e['iban_nummer'], 10))
    a(el('ibannaam', e['iban_naam_rekeninghouder'], 10))
    a(el('relatietotleerling', e['aanvrager_relatie_tot_leerling'], 10))
    a('        </fleerlingenvervoerv3gegevensburger>')
    if organisatie:
        # AANNAME: blok- en veldnamen nog niet in een echte capture gezien (zie README).
        naam = e['aanvrager_naam'].split(' ')
        a('        <fleerlingenvervoerv3gegevensorganisatie>')
        a(el('bedrijfsnaam', e['aanvrager_organisatie_naam'], 10))
        a(el('voornamen', naam[0], 10))
        a(el('tussenvoegsel', ' '.join(naam[1:-1]), 10))
        a(el('achternaam', naam[-1], 10))
        a(el('telefoonnummer', e['aanvrager_telefoonnummer'], 10))
        a('        </fleerlingenvervoerv3gegevensorganisatie>')
    l = leerling
    a('        <fleerlingenvervoerv3gegevensleerling>')
    a(el('bsnleerling', l['inp.bsn'], 10))
    a(el('voornamen', l['voornamen'], 10))
    a(el('tussenvoegsel', l['voorvoegselGeslachtsnaam'], 10))
    a(el('achternaam', l['geslachtsnaam'], 10))
    a(el('geslacht', GESLACHT[l['geslachtsaanduiding']], 10))
    a(el('geboortedatum', jjjjmmdd_naar_formulier(l['geboortedatum']), 10))
    a(el('postcode', l['aoa.postcode'], 10))
    a(el('nummer', l['aoa.huisnummer'], 10))
    a(el('huisletter', l['aoa.huisletter'], 10))
    a(el('nummertoevoeging', l['aoa.huisnummertoevoeging'], 10))
    a(el('straat', l['gor.openbareRuimteNaam'], 10))
    a(el('woonplaats', l['wpl.woonplaatsNaam'], 10))
    a('        </fleerlingenvervoerv3gegevensleerling>')
    # AANNAME: eigenbijdrage-blok zoals in het formulier van juli 2026; zat niet in de capture van 8 sep.
    a('        <fleerlingenvervoerv3eigenbijdrage>')
    a('          <newyear>')
    a(el('hetverzamelinkomen', e['eigenbijdrage_verzamelinkomen_vorig_jaar'], 12))
    a('          </newyear>')
    a(el('belastingaangifte', e['eigenbijdrage_upload_belastingaangifte'], 10))
    a('        </fleerlingenvervoerv3eigenbijdrage>')
    a('        <fleerlingenvervoerv3vervoer>')
    a(el('typevergoedingvervoer', e['vervoer_type'], 10))
    a(el('bijlagen', e['vervoer_upload_vervoersverklaring'], 10))
    if e['vervoer_type'] == 'Groepstaxi vervoer':
        # Tijden zoals het formulier ze levert. Sinds contract v1.7 gaan ze niet mee naar
        # CAReL; ze staan hier om aan te tonen dat de mapping ze laat liggen.
        a('          <taxi>')
        for dag, heen, terug in (('maandag', '08:00', '15:00'), ('dinsdag', '08:00', '15:00'),
                                 ('woensdag', '08:00', '12:30'), ('donderdag', '', '15:00'),
                                 ('vrijdag', '08:00', '')):
            a(el(dag + 'heentijdstip', heen, 12))
            a(el(dag + 'terugtijdstip', terug, 12))
        a('          </taxi>')
    a('        </fleerlingenvervoerv3vervoer>')
    a('        <fleerlingenvervoerv3toelichting>')
    a(el('extratoelichting', e['toelichting'], 10))
    a('        </fleerlingenvervoerv3toelichting>')
    a('      </answers>')
    a('    </form>')
    a('  </ELEMENTEN>')
    a('</FORMULIER>')
    return '\n'.join(r) + '\n'


def soapverzoek(form_xml, bsn_aanvrager):
    def b64(data):
        s = base64.b64encode(data).decode('ascii')
        return '\n'.join(s[i:i + 76] for i in range(0, len(s), 76))
    return ('<soapenv:Envelope xmlns:soapenv="http://schemas.xmlsoap.org/soap/envelope/" xmlns:tem="http://tempuri.org/">\n'
            '    <soapenv:Header/>\n'
            '    <soapenv:Body>\n'
            '        <tem:opslaanAanvraagNatuurlijkPersoon>\n'
            '            <tem:afzenderbsn>%s</tem:afzenderbsn>\n'
            '            <tem:aanvraagtype>leerlingenvervoer</tem:aanvraagtype>\n'
            '            <tem:omschrijving>aanvraag leerlingenvervoer</tem:omschrijving>\n'
            '            <tem:vertrouwelijkheid>intern</tem:vertrouwelijkheid>\n'
            '            <tem:aanvraagpdfname>Aanvraag Leerlingenvervoer.pdf</tem:aanvraagpdfname>\n'
            '            <tem:aanvraagpdfdata>%s</tem:aanvraagpdfdata>\n'
            '            <tem:aanvraagxmldata>%s</tem:aanvraagxmldata>\n'
            '        </tem:opslaanAanvraagNatuurlijkPersoon>\n'
            '    </soapenv:Body>\n'
            '</soapenv:Envelope>\n') % (bsn_aanvrager, b64(PDF), b64(form_xml.encode('utf-8')))


def main():
    project = open(PROJECT, encoding='utf-8').read()
    for letter, stap in SCENARIO_STAPPEN.items():
        extra, leerling, bsn, kenmerk = velden(lees_stap(project, stap))
        form_xml = formulier(extra, leerling, bsn, kenmerk)
        with open(os.path.join(HIER, 'formulier_%s.xml' % letter), 'w', encoding='utf-8', newline='\n') as f:
            f.write(form_xml)
        with open(os.path.join(HIER, 'opslaan_%s.xml' % letter), 'w', encoding='utf-8', newline='\n') as f:
            f.write(soapverzoek(form_xml, bsn))
        print('scenario %s: %s' % (letter, stap))


if __name__ == '__main__':
    main()
