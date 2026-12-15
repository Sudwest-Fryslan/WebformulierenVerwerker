# -*- coding: utf-8 -*-
"""Vergelijkt wat de integratie naar CAReL stuurde met de goedgekeurde directe berichten.

Leest de zakLk01-berichten uit het logbestand van de lokale CAReL-stub
(e2e/stubs/lokale_stubs.py schrijft ze in stub_7771.log) en legt ze per scenario
naast de directe teststap 03a-03e uit het SoapUI-project. Het scenario wordt
herkend aan het kenmerk (SWF-voorbeeld-A-..., enz.).

Wat per verzending verschilt, telt niet mee: referentienummer, tijdstipBericht,
zaakidentificatie, startdatum en registratiedatum. Al het andere moet gelijk zijn:
zaakniveau, leerling, aanvrager en elk vrij veld, met naam en waarde. Ook een veld
dat de integratie extra stuurt of mist, is een verschil.

Gebruik:
    python e2e/carel-invoer/vergelijk_met_contract.py <pad naar stub_7771.log>
"""
import os
import re
import sys
import xml.etree.ElementTree as ET

HIER = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HIER)
from maak_invoerberichten import PROJECT, SCENARIO_STAPPEN, lees_stap  # noqa: E402

NS = {'ZKN': 'http://www.egem.nl/StUF/sector/zkn/0310',
      'StUF': 'http://www.egem.nl/StUF/StUF0301',
      'BG': 'http://www.egem.nl/StUF/sector/bg/0310'}
VARIABEL = {'referentienummer', 'tijdstipBericht', 'identificatie', 'startdatum', 'registratiedatum'}
VARIABELE_ATTRIBUTEN = {'{%s}sleutelVerzendend' % NS['StUF']}


def zak(tekst):
    m = re.search(r'<(\w+:)?zakLk01\b.*?</(\w+:)?zakLk01>', tekst, re.S)
    if not m:
        return None
    blok = m.group(0)
    # Namespace-declaraties van de envelop meenemen als het blok ze zelf niet heeft.
    if 'xmlns:ZKN' not in blok.split('>', 1)[0]:
        blok = blok.replace('zakLk01', 'zakLk01 xmlns:ZKN="%s" xmlns:StUF="%s" xmlns:BG="%s" '
                            'xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance"'
                            % (NS['ZKN'], NS['StUF'], NS['BG']), 1)
    return ET.fromstring(blok)


def vlak(e, pad=''):
    """Zet een bericht om in een lijst (pad, waarde) zonder volgorde-afhankelijkheid binnen extraElementen."""
    uit = []
    naam = e.tag.split('}')[-1]
    if naam == 'extraElement':
        pad = pad + '/extraElement[%s]' % e.get('{%s}naam' % NS['StUF'], e.get('naam'))
    else:
        pad = pad + '/' + naam
    for k, v in sorted(e.attrib.items()):
        if k not in VARIABELE_ATTRIBUTEN:
            uit.append((pad + '/@' + k.split('}')[-1], v))
    kinderen = list(e)
    if not kinderen:
        if naam not in VARIABEL:
            uit.append((pad, (e.text or '').strip()))
    for k in kinderen:
        uit.extend(vlak(k, pad))
    return uit


def scenario_van(bericht):
    k = bericht.find('.//ZKN:kenmerk/ZKN:kenmerk', NS)
    m = re.search(r'voorbeeld-([A-E])-', k.text or '') if k is not None else None
    return m.group(1) if m else None


def main():
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    project = open(PROJECT, encoding='utf-8').read()
    verwacht = {}
    for letter, stap in SCENARIO_STAPPEN.items():
        tekst = lees_stap(project, stap)
        verwacht[letter] = sorted(vlak(zak(tekst)))
    log = open(sys.argv[1], encoding='utf-8', errors='replace').read()
    ontvangen = {}
    for deel in log.split('\n=====\n'):
        b = zak(deel)
        if b is not None and scenario_van(b):
            ontvangen[scenario_van(b)] = sorted(vlak(b))  # laatste verzending per scenario telt
    fouten = 0
    for letter in sorted(SCENARIO_STAPPEN):
        if letter not in ontvangen:
            print('scenario %s: NIET ONTVANGEN' % letter)
            fouten += 1
            continue
        v, o = dict(verwacht[letter]), dict(ontvangen[letter])
        verschillen = []
        for pad in sorted(set(v) | set(o)):
            if v.get(pad) != o.get(pad):
                verschillen.append('  %s\n    verwacht: %r\n    gestuurd: %r' % (pad, v.get(pad), o.get(pad)))
        if verschillen:
            fouten += 1
            print('scenario %s: %d verschil(len)' % (letter, len(verschillen)))
            print('\n'.join(verschillen))
        else:
            print('scenario %s: gelijk aan %s (%d velden)' % (letter, SCENARIO_STAPPEN[letter], len(v)))
    sys.exit(1 if fouten else 0)


if __name__ == '__main__':
    main()
