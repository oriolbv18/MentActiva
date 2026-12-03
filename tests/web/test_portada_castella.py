"""Portada en castellà (es/index.html): surt d'index.html, no hi queda català, cap enllaç trencat, el botó d'idioma va i torna, el formulari i la demo són en castellà,
l'app s'obre en castellà la primera vegada i respecta qui ja havia triat. Ús: python tests/web/test_portada_castella.py"""
import functools, http.server, pathlib, re, subprocess, sys, threading
from playwright.sync_api import sync_playwright
try: sys.stdout.reconfigure(encoding='utf-8')
except Exception: pass
ARREL = pathlib.Path(__file__).resolve().parent.parent.parent
errors = []
def comprova(ok, text): print('  ✓' if ok else '  ✗', text); ok or errors.append(text)
CATALA = re.compile(r"\b(amb|per a|qui cuida la|jocs?|dels|aquest[a]?|això|només|teu|seva|lletra|sense|dades|setmanes|prova-la|perquè|avui|i la seva|gran[s]? i)\b|l·l|ç", re.I)

class H(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass
srv = http.server.ThreadingHTTPServer(('127.0.0.1', 0), functools.partial(H, directory=str(ARREL))); threading.Thread(target=srv.serve_forever, daemon=True).start()
base = f'http://127.0.0.1:{srv.server_address[1]}/'

abans = (ARREL / 'es' / 'index.html').read_bytes(); subprocess.run([sys.executable, str(ARREL / 'tools' / 'genera-es.py')], check=True, capture_output=True)
comprova(abans == (ARREL / 'es' / 'index.html').read_bytes(), "es/index.html és al dia amb index.html")
t = abans.decode('utf-8'); ca = (ARREL / 'index.html').read_text(encoding='utf-8')
for r in set(re.findall(r'(?:href|src|data-webm|data-mp4)="(\.\./[^"#?]+)', t)) | {x.strip().split()[0] for s in re.findall(r'srcset="([^"]+)"', t) for x in s.split(',')}:
    if not (ARREL / 'es' / r).resolve().exists(): comprova(False, 'fitxer inexistent: ' + r)
comprova('img/web/es/hero.webm' in t and 'img/web/es/inici-360.webp' in t, 'les captures i el vídeo són els castellans')
comprova(len(re.findall(r'img/web/(?!es/)[\w/-]+\.webp', t)) == len(re.findall(r'img/web/logo-76\.webp', t)), 'cap captura catalana (només el logo és compartit)')
comprova('hreflang="es"' in t and 'hreflang="es"' in ca and 'https://mentactiva.app/es/' in (ARREL / 'sitemap.xml').read_text(encoding='utf-8'), 'hreflang i sitemap')

with sync_playwright() as p:
    nav = p.chromium.launch(); errs = []
    for ample, alt in ((320, 640), (390, 844), (820, 1180), (1080, 800), (1160, 800), (1280, 800), (1366, 800), (1440, 900)):
        for ruta in ('index.html', 'es/index.html'):
            pg = nav.new_page(viewport={'width': ample, 'height': alt}); pg.on('pageerror', lambda e: errs.append(str(e))); pg.on('response', lambda r: r.status >= 400 and errs.append(f'{r.status} {r.url}')); pg.goto(base + ruta); pg.wait_for_timeout(700)
            m = pg.evaluate("""() => { const a = document.querySelector('.l-idioma').getBoundingClientRect(), caps = [...document.querySelectorAll('#capcalera .l-ample > *, .l-nav > a')].filter(e => e.offsetParent).map(e => e.getBoundingClientRect());
                const nav = document.querySelector('.l-nav'), aire = nav.offsetParent ? nav.getBoundingClientRect().left - document.querySelector('#capcalera .l-marca').getBoundingClientRect().right : 99;
                return { aire, sobra: document.documentElement.scrollWidth - innerWidth, w: a.width, h: a.height, dreta: document.querySelector('#capcalera .l-ample').getBoundingClientRect().right - Math.max(...caps.map(r => r.right)), alt: Math.max(...[...document.querySelectorAll('.l-nav > a, .l-idioma')].filter(e => e.offsetParent).map(e => e.getBoundingClientRect().height)) }; }""")
            comprova(m['sobra'] <= 0 and m['w'] >= 44 and m['h'] >= 44 and m['dreta'] >= 8 and m['aire'] >= 8 and m['alt'] < 60, f'{ruta} a {ample}px: la capçalera hi cap i el botó d\'idioma fa 44 px ({m})')
            pg.close()
    pg = nav.new_page(viewport={'width': 390, 'height': 844}); pg.on('pageerror', lambda e: errs.append(str(e))); pg.goto(base + 'index.html'); pg.wait_for_timeout(400)
    comprova(pg.evaluate('document.documentElement.lang') == 'ca', 'la portada inicial continua en català')
    pg.click('.l-idioma'); pg.wait_for_timeout(700); comprova(pg.evaluate('document.documentElement.lang') == 'es' and '/es/' in pg.url, 'el botó porta al castellà')
    cos = pg.evaluate("""() => { const o = []; const w = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT); while (w.nextNode()) { const n = w.currentNode, e = n.parentElement; if (n.data.trim() && !e.closest('script,style,noscript,[lang=ca]')) o.push(n.data.trim()); }
        document.querySelectorAll('[alt],[aria-label]').forEach(e => { if (!e.closest('[lang=ca]')) o.push(e.getAttribute('alt') || e.getAttribute('aria-label') || ''); }); return o; }""")
    quedes = [x for x in cos if CATALA.search(x)]; comprova(not quedes, f'no queda català ({quedes[:6]})')
    comprova(any(x in ('Buenos días', 'Buenas tardes', 'Buenas noches') for x in cos), 'la salutació és en castellà')
    pg.evaluate("document.getElementById('jocs').scrollIntoView()"); pg.wait_for_timeout(900)
    comprova('Todos' in pg.inner_text('#filtresJocs') and '2 jugadores' in pg.inner_text('#filtresJocs'), 'els filtres dels jocs')
    pg.click('#formContacte button[type=submit]'); pg.wait_for_timeout(200); comprova('Escribe tu nombre.' in pg.inner_text('#formContacte'), 'els avisos del formulari')
    pg.click('#demoPlay'); pg.wait_for_timeout(5000); fr = pg.frame_locator('#demoPantalla iframe'); comprova('Mis juegos' in fr.locator('body').inner_text(), 'la demo incrustada és en castellà')
    pg.click('.l-idioma'); pg.wait_for_timeout(600); comprova(pg.evaluate('document.documentElement.lang') == 'ca', 'i torna al català')
    pg.click('#btnMenu'); pg.wait_for_timeout(400); comprova(pg.locator('#menuMobil a[lang=es]').is_visible(), 'el menú mòbil també ho té'); pg.close()
    # l'app
    c = nav.new_context(viewport={'width': 390, 'height': 844}); pg = c.new_page(); pg.on('pageerror', lambda e: errs.append(str(e))); pg.goto(base + 'app/index.html?lang=es'); pg.wait_for_timeout(3500)
    comprova(pg.evaluate('document.documentElement.lang') == 'es' and pg.evaluate('ajustes.idioma') == 'es', "l'app s'obre en castellà la primera vegada"); pg.goto(base + 'app/index.html'); pg.wait_for_timeout(2500); comprova(pg.evaluate('ajustes.idioma') == 'es', 'i es recorda')
    pg.evaluate("ajustes.idioma = 'ca'; guardarAjustes()"); pg.goto(base + 'app/index.html?lang=es'); pg.wait_for_timeout(2500); comprova(pg.evaluate('ajustes.idioma') == 'ca', 'qui ja ha triat el català el conserva'); c.close()
    c = nav.new_context(); pg = c.new_page(); pg.goto(base + 'app/index.html'); pg.wait_for_timeout(2000); comprova(pg.evaluate('ajustes.idioma') == 'ca', "sense ?lang=es l'app continua en català"); c.close()
    comprova(not errs, f'cap error ({errs[:4]})'); nav.close()
srv.shutdown(); print('TOT BÉ' if not errors else f'{len(errors)} ERRORS'); sys.exit(bool(errors))
