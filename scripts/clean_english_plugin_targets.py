#!/usr/bin/env python3
"""Replace English plugin terms in Swedish canonical terminology targets."""
import argparse
import csv
import importlib.util
import io
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location('exports', ROOT / 'scripts/exports.py')
exports = importlib.util.module_from_spec(spec)
spec.loader.exec_module(exports)

PROTECTED = re.compile(
    r'(?s:``.*?``|`[^`]*`|:bl-icon:`[^`]+`{1,2}|'
    r'<(?:code|tt|kbd|pre)[^>]*>.*?</(?:code|tt|kbd|pre)>)|'
    r'(?i:%\{[^}]+\}|%\([^)]*\)[#0 +\-]?(?:\d+)?(?:\.\d+)?[a-zA-Z]|'
    r'%<-.*?%>|%[A-Za-z_]\w*|@[A-Za-z_]\w*|--[\w-]+|-plugin-opt\b|'
    r'-fplugin-arg-[\w-]+|plugintimings\.log\b)|'
    r'\b(?:[A-Z][A-Za-z0-9]*Plugin|\w*plugin_\w*)\b'
)
FORMS = re.compile(r'(?i)\b[\w-]*plug(?:-?in)[\w-]*\b')
EXACT = {
    'Preparing plugin browser': 'Förbereder bläddraren för insticksmoduler',
    '&Plugins': '&Insticksmoduler',
    'Available new pluginviews': 'Tillgängliga nya vyer för insticksmoduler',
    'Install new Plugins...': 'Installera nya insticksmoduler…',
    'New plugin “%s” available': 'En ny insticksmodul ”%s” är tillgänglig',
    'Plugin not found': 'Insticksmodulen hittades inte',
    'Plugin not found.': 'Insticksmodulen hittades inte.',
    'Plugin not found (%1)': 'Insticksmodulen hittades inte (%1)',
    'Plugin not found: %1': 'Insticksmodulen hittades inte: %1',
    'Plugin not found: “%s”': 'Insticksmodulen ”%s” hittades inte',
    'This is a new plugin': 'Det här är en ny insticksmodul',
    'plugin not initialized': 'Insticksmodulen har inte initierats',
    'Active Python plugins': 'Aktiva Python-insticksmoduler',
    'Check Plugins Configuration': 'Kontrollera konfigurationen av insticksmoduler',
    'Available QGIS Authentication Method Plugins': 'Tillgängliga QGIS-insticksmoduler för autentiseringsmetoder',
    'Available QGIS Data Provider Plugins': 'Tillgängliga QGIS-insticksmoduler för datakällor',
    'Available Qt Database Plugins': 'Tillgängliga insticksmoduler för Qt-databaser',
    'Available Qt Image Plugins': 'Tillgängliga insticksmoduler för Qt-bilder',
    'Blacklist this plugin': 'Svartlista den här insticksmodulen',
    'Disabling a Plugin': 'Inaktivera en insticksmodul',
    'Enabling a Plugin': 'Aktivera en insticksmodul',
    'Disable Plugin': 'Inaktivera insticksmodulen',
    'Disable plugin': 'Inaktivera insticksmodulen',
    'Downgrade Plugin': 'Nedgradera insticksmodulen',
    'Display plugin': 'Visa insticksmodulen',
    'Close the Plugin Browser screen': 'Stäng skärmen för insticksmodulbläddraren',
    'Check spelling (with plugin).': 'Kontrollera stavning med en insticksmodul.',
    'Checking provider plugins': 'Kontrollerar insticksmoduler för datakällor',
    'Enable VPS-Plugin': 'Aktivera VPS-insticksmodulen',
    'Additional trusted composer plugins': 'Ytterligare betrodda Composer-insticksmoduler',
    'Plugin manager': 'Insticksmodulhanterare',
    'This plugin is broken': 'Den här insticksmodulen är trasig',
    'This plugin is deprecated': 'Den här insticksmodulen är föråldrad',
    'Time Navigator Plug-in': 'Insticksmodul för tidsnavigering',
    'Trusted composer plugin': 'Betrodd Composer-insticksmodul',
    'Try the QGIS plugin OGR-Layer-Konverter.': 'Prova insticksmodulen OGR-Layer-Konverter i QGIS.',
    'Unable to get driver %1': 'Kan inte hämta drivrutinen %1',
    'Unable to load %1 provider': 'Kan inte läsa in dataleverantören %1',
    'Uninstall Plugin': 'Avinstallera insticksmodulen',
    'Uninstall the selected plugin': 'Avinstallera den valda insticksmodulen',
    'Upgrade Experimental Plugin': 'Uppgradera den experimentella insticksmodulen',
    'Upgrade Plugin': 'Uppgradera insticksmodulen',
    'Upgrade Plugin from the archive': 'Uppgradera insticksmodulen från arkivet',
    'Upgrade all upgradeable plugins': 'Uppgradera alla uppgraderingsbara insticksmoduler',
    'VFS plugins and scripts:': 'VFS-insticksmoduler och skript:',
    'VNC plugin for Remmina': 'VNC-insticksmodul för Remmina',
    'VPS-Plugin Information': 'Information om VPS-insticksmodulen',
    'Versions plugin is not enabled': 'Insticksmodulen Versions är inte aktiverad',
    'View the Plugins ChangeLog': 'Visa ändringsloggen för insticksmoduler',
    'View the Plugins ChangeLog File': 'Visa filen med ändringsloggen för insticksmoduler',
    'View the Plugins Readme File': 'Visa README-filen för insticksmoduler',
    'X2Go plugin loaded.': 'Insticksmodulen för X2Go har lästs in.',
    '[Plugin] group not found': 'Gruppen [Insticksmodul] hittades inte',
    '_Configure Spell Checker plugin...': '_Konfigurera stavningskontrollens insticksmodul…',
    'execute cuts (requires MovieCut plugin)': 'kör klipp (kräver insticksmodulen MovieCut)',
    'extensible profile plugin architecture': 'utbyggbar arkitektur för profilinsticksmoduler',
    'file system plugin for libblockdev': 'filsystemsinsticksmodul för libblockdev',
    'invalid plugin state %1': 'ogiltigt tillstånd för insticksmodulen %1',
    'plugins api documentation': 'API-dokumentation för insticksmoduler',
    'plugins for rhythmbox music player': 'insticksmoduler för musikspelaren Rhythmbox',
    'the georeferencer plugin': 'georefereringsinsticksmodulen',
    'Lens Distortion Estimator Plug-in': 'Insticksmodul för linsförvrängningsberäkning',
    'Oculars Plug-in': 'Oculars-insticksmodul',
    'Plug-in object': 'insticksmodulobjekt',
    'Remote Sync Plug-in': 'Remote Sync-insticksmodul',
    'Remote Sync Plug-in Configuration': 'Konfiguration av Remote Sync-insticksmodulen',
    'Set plug-in thumb': 'Ange miniatyrbild för insticksmodulen',
}


def translate_target(text, source):
    saved = []
    text = re.sub(
        r'`?:bl-icon:`[^`]+`{1,2}',
        lambda m: (saved.append(m.group()) or f'QZP{len(saved)-1}QZ'),
        text,
    )
    text = PROTECTED.sub(lambda m: (saved.append(m.group()) or f'QZP{len(saved)-1}QZ'), text)
    text = re.sub(r'(?i)plugin-webbläsaren', 'webbläsaren för insticksmoduler', text)
    text = re.sub(r'(?i)plugin-webbläsare', 'webbläsare för insticksmoduler', text)
    text = re.sub(r'(?i)plugin-programmet', 'insticksprogrammet', text)
    text = re.sub(r'(?i)plugin-åtgärdslogg', 'insticksmodulernas åtgärdslogg', text)
    text = re.sub(r'(?i)plugin-hooks', 'insticksmodulernas krokar', text)
    text = re.sub(r'(?i)plugin-behörigheter', 'behörigheter för insticksmoduler', text)
    text = re.sub(r'(?i)plugin-hantering', 'hantering av insticksmoduler', text)
    text = re.sub(r'(?i)plugin-administration', 'administration av insticksmoduler', text)
    text = re.sub(r'(?i)plugin-information', 'information om insticksmoduler', text)
    text = re.sub(r'(?i)plugin-katalogen', 'katalogen för insticksmoduler', text)
    text = re.sub(r'(?i)plugin-mappen', 'mappen för insticksmoduler', text)
    text = re.sub(r'(?i)plugin-installationer', 'installationer av insticksmoduler', text)
    text = re.sub(r'(?i)plugin-stöd', 'stöd för insticksmoduler', text)
    text = re.sub(r'(?i)plugin-data', 'insticksmoduldata', text)
    text = re.sub(r'(?i)plugin-körbara', 'insticksmodulernas körbara filer', text)
    text = re.sub(r'(?i)plugin-id', 'insticksmodulens ID', text)
    text = re.sub(r'(?i)plugin-paket', 'insticksmodulpaket', text)
    text = re.sub(r'(?i)plugin-arkiv', 'insticksmodularkiv', text)

    forms = {
        'plugin': 'insticksmodul', 'plugins': 'insticksmoduler',
        'pluginen': 'insticksmodulen', 'pluginet': 'insticksmodulen',
        'pluginets': 'insticksmodulens', 'pluginer': 'insticksmoduler',
        'plug-in': 'insticksmodul', 'plug-ins': 'insticksmoduler',
    }

    def replace(match):
        word = match.group()
        lower = word.lower()
        if re.search(r'[a-z][A-Z]', word) and '-' not in word or '_' in word or word.startswith('-'):
            return word
        if lower in forms:
            result = forms[lower]
        elif lower.endswith('-plug-in'):
            result = lower[:-8] + '-insticksmodul'
        elif lower.endswith('-plugin'):
            result = lower[:-7] + '-insticksmodul'
        elif lower.endswith('plug-ins'):
            result = lower[:-8] + 'insticksmoduler'
        elif lower.endswith('plugins'):
            result = lower[:-7] + 'insticksmoduler'
        elif lower.endswith('plug-in'):
            result = lower[:-7] + 'insticksmodul'
        elif lower.endswith('plugin'):
            result = lower[:-6] + 'insticksmodul'
        elif lower.startswith('plugin-'):
            result = 'insticksmodul' + lower[7:]
        else:
            result = lower.replace('plugin', 'insticksmodul').replace('plug-in', 'insticksmodul')
        return result[:1].upper() + result[1:] if word[:1].isupper() and result[:1].islower() else result

    text = FORMS.sub(replace, text)
    text = EXACT.get(source, text)
    text = re.sub(r'\b(ett|Ett) insticksmodul\b', lambda m: 'En insticksmodul' if m.group(1)[0].isupper() else 'en insticksmodul', text)
    text = re.sub(r'\bdetta insticksmodul\b', 'den här insticksmodulen', text, flags=re.I)
    text = re.sub(r'\b(ladda|installera|inaktivera|aktivera|hantera|nedgradera|visa|avinstallera|uppgradera) insticksmodul\b', r'\1 insticksmodulen', text, flags=re.I)
    text = text.replace('python insticksmodul', 'Python-insticksmodul').replace('Python insticksmodul', 'Python-insticksmodul')
    text = text.replace('composer-insticksmodul', 'Composer-insticksmodul').replace('Vps-insticksmodul', 'VPS-insticksmodul')
    text = text.replace('Vnc-insticksmodul', 'VNC-insticksmodul').replace('X2go-insticksmodul', 'X2Go-insticksmodul')
    text = text.replace('Metasök-insticksmodul', 'MetaSök-insticksmodul').replace('(%insticksmoduler)', '(%plugins)')
    text = re.sub(r'QZP(\d+)QZ', lambda m: saved[int(m.group(1))], text)
    return text


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--apply', action='store_true', help='write the reviewed target corrections')
    args = parser.parse_args()
    path = ROOT / 'termbank-flat.csv'
    with path.open(encoding='utf-8', newline='') as stream:
        rows = list(csv.DictReader(stream))
    changed = []
    for row in rows:
        revised = translate_target(row['canonical'], row['source'])
        if revised != row['canonical']:
            changed.append((row['source'], row['canonical'], revised))
            row['canonical'] = revised
    bad = [(row['source'], exports.forbidden_plugin_terms(row['canonical']))
           for row in rows if exports.forbidden_plugin_terms(row['canonical'])]
    if bad:
        raise SystemExit(f'Unreviewed visible plugin targets remain: {bad[:10]!r}')
    print(f'{len(changed)} target rows will change; no visible plugin terms remain.')
    if not args.apply:
        return
    report = ROOT / 'plugin-term-cleanup.tsv'
    report.write_text('source\told target\tnew target\n' +
                      '\n'.join('\t'.join(row) for row in changed) + '\n', encoding='utf-8')
    new_targets = {source: new for source, _old, new in changed}
    with path.open(encoding='utf-8', newline='') as stream:
        physical_lines = stream.readlines()
    reader = csv.DictReader(io.StringIO(''.join(physical_lines), newline=''))
    reader.fieldnames
    output = physical_lines[:reader.line_num]
    first_line = reader.line_num
    for row in reader:
        record_lines = physical_lines[first_line:reader.line_num]
        first_line = reader.line_num
        source = row['source']
        if source not in new_targets:
            output.extend(record_lines)
            continue
        old_record = ''.join(record_lines)
        ending = '\r\n' if old_record.endswith('\r\n') else old_record[-1:] if old_record.endswith(('\n', '\r')) else ''
        row['canonical'] = new_targets[source]
        buffer = io.StringIO(newline='')
        csv.DictWriter(buffer, fieldnames=['source', 'canonical', 'confidence'], lineterminator='').writerow(row)
        output.append(buffer.getvalue() + ending)
    with path.open('w', encoding='utf-8', newline='') as stream:
        stream.write(''.join(output))


if __name__ == '__main__':
    main()
