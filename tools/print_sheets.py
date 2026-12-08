"""Render A4 sheets of an atlas to PDF with headless Chrome, and optionally print them.

usage: python tools/print_sheets.py prints/family.json [--print]
The JSON lists sheets: {"atlas": "genesis", "name": "file stem", "sheet": {mode, routes, view?, or, steps, lang}}.
Each sheet opens <atlas>/index.html#sheet=<json>; the page replaces itself with the A4 sheet, Chrome saves the PDF.
"""
import sys, os, json, subprocess, tempfile, urllib.parse, shutil
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CHROME = shutil.which('google-chrome') or shutil.which('chromium')

def render(atlas, sheet, out):
    url = 'file://' + os.path.join(ROOT, atlas, 'index.html') + '#sheet=' + urllib.parse.quote(json.dumps(sheet))
    with tempfile.TemporaryDirectory() as prof:
        subprocess.run([CHROME, '--headless=new', '--no-sandbox', f'--user-data-dir={prof}', '--no-pdf-header-footer', '--run-all-compositor-stages-before-draw',
                        '--virtual-time-budget=30000', f'--print-to-pdf={out}', url], check=True, capture_output=True, timeout=180)

if __name__ == '__main__':
    spec = json.load(open(sys.argv[1]))
    outdir = os.path.join(os.path.dirname(os.path.abspath(sys.argv[1])))
    pdfs = []
    for s in spec:
        out = os.path.join(outdir, s['name'] + '.pdf')
        render(s['atlas'], s['sheet'], out)
        info = subprocess.run(['pdfinfo', out], capture_output=True, text=True).stdout
        pages = next((l.split()[-1] for l in info.splitlines() if l.startswith('Pages')), '?')
        size = next((l.split(':', 1)[1].strip() for l in info.splitlines() if l.startswith('Page size')), '?')
        print(f'{out}  pages={pages}  {size}')
        pdfs.append(out)
    if '--print' in sys.argv:
        for p in pdfs:
            subprocess.run(['lp', '-o', 'media=A4', '-o', 'fit-to-page', '-o', 'cupsPrintQuality=High', '-o', 'ColorModel=RGB', p], check=True)
            print('sent', os.path.basename(p))
