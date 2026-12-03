"""Castellà de punta a punta: recorre totes les pantalles i totes les pestanyes del cuidador amb les dades d'exemple, en català i en castellà,
i diu quins textos surten IGUALS en els dos idiomes i no són a la llista blanca. També comprova l'enllaç ?demo=1&lang=es dels QR.
Ús: python tests/v201/test_castella_tot.py [--tot]"""
import pathlib, re, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent))
from playwright.sync_api import sync_playwright
try: sys.stdout.reconfigure(encoding='utf-8')
except Exception: pass
APP = (pathlib.Path(__file__).resolve().parent.parent.parent / 'app' / 'index.html').as_uri()
RECULL = """() => { const t = {}; const arrels = [document.body];
  const w = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT); let n;
  while ((n = w.nextNode())) { const s = n.data.replace(/\\s+/g, ' ').trim(), e = n.parentElement; if (!s || !/[A-Za-zÀ-ÿ]{2}/.test(s) || e.closest('script, style, noscript') || (e.offsetParent === null && !e.closest('svg, option, .modal-fons.actiu'))) continue; if (e.closest('option') && e.closest('select').offsetParent === null) continue; t[s] = e.closest('[data-no-i18n]') ? 'no-i18n' : ''; }
  document.querySelectorAll('input').forEach(i => { if (i.offsetParent !== null && i.value && /[A-Za-z]{2}/.test(i.value) && ['text', 'search'].includes(i.type)) t[i.value] = 'valor'; });
  document.querySelectorAll('[aria-label],[placeholder],[title],[alt]').forEach(e => ['aria-label', 'placeholder', 'title', 'alt'].forEach(a => { const v = e.getAttribute(a); if (v && e.offsetParent !== null) t[v.trim()] = a; })); return t; }"""
PANTALLES = ['inici', 'meusJocs', 'comVaig', 'medalles', 'medallesEdita', 'album', 'selectorResident', 'menuJocs', 'grupActivitat', 'testCognitiu', 'configuracio', 'familia', 'resumFamilia', 'missatgeria', 'calFamiliar', 'privadesa', 'condicions', 'sobre', 'feedback']

def recorre(p, llengua):
    vist = {}; b = p.chromium.launch(); ctx = b.new_context(bypass_csp=True, viewport={'width': 1180, 'height': 900}, locale='es-ES'); pg = ctx.new_page(); errs = []
    pg.on('pageerror', lambda e: errs.append(str(e)))
    pg.goto(APP); pg.evaluate(f"localStorage.setItem('mentA_onboarding_vist','1');localStorage.setItem('mentA_zoom_vist','1');localStorage.setItem('mentA_guia_vista','1');ajustes.idioma='{llengua}';guardarAjustes()")
    pg.reload(); pg.wait_for_timeout(1500); pg.evaluate("window.__medallaManual=true")
    def mira(nom, codi=None, espera=450):
        if codi:
            try: pg.evaluate(codi)
            except Exception as e: errs.append(nom + ': ' + str(e)[:150])
        pg.wait_for_timeout(espera)
        for k, v in pg.evaluate(RECULL).items(): vist.setdefault(k, (nom, v))
    mira('inici convidat'); mira('parella convidat', "obrirJugarAmbAlgu()"); mira('parella triada', "parellaTriaUsuari('')")
    pg.evaluate("carregarDemo(); cuidadorObert=true; canviarUsuari('u_demo_1')")
    for s in PANTALLES: mira(s, f"cuidadorObert=true; {'renderMenuJocs();' if s == 'menuJocs' else ''} mostrarPantalla('{s}')")
    for rol in ('familia', 'residencia'):
        pg.evaluate(f"ajustes.rol='{rol}'; guardarAjustes(); cuidadorObert=true; canviarUsuari('u_demo_1'); entraCuidador()"); pg.wait_for_timeout(500)
        for u in ('u_demo_1', 'u_demo_2', 'u_demo_3'):
            try: pg.evaluate(f"cuidadorObert=true; canviarUsuari('{u}'); entraCuidador()")
            except Exception as e: errs.append(u + str(e)[:80]); continue
            for tab in pg.evaluate("[...document.querySelectorAll('#cuidador [role=tab]')].map(x => x.id + '|' + (x.getAttribute('onclick') || '') + '|' + JSON.stringify(x.dataset))"):
                m = re.search(r"cuTria\('(\w+)'", tab) or re.search(r'"(?:seccio|cu|tab|pestanya)":"(\w+)"', tab)
                if m: mira(f'cuidador {rol}/{m[1]}', f"cuTria('{m[1]}')", 600)
            if u == 'u_demo_1': print(llengua, rol, 'pestanyes', len(pg.evaluate("[...document.querySelectorAll('#cuidador [role=tab]')].map(x=>1)")))
        mira('selector ' + rol, "mostrarPantalla('selectorResident')")
    for m in pg.evaluate("[...document.querySelectorAll('.modal-fons')].map(m => m.id)"):
        mira('modal ' + m, f"document.querySelectorAll('.modal-fons.actiu').forEach(x=>x.classList.remove('actiu')); document.getElementById('{m}').classList.add('actiu')", 150)
    b.close(); return vist, errs

IGUALS = re.compile(r"^(MentA.*|Josep.*|Maria.*|Antoni.*|Rosa.*|[A-ZÀ-Ý]{1,3}|\d.*|Bingo|Sudoku|Memory|Stroop|Dominó|Dames|JUGAR|Jugar|Català|Castellano|PIN|PDF|CSV|JSON|No|Normal|Total|Plan|Pla|Sobre MentA)$")
CATALA = re.compile(r"[àèòç]|·\w|[a-z]ó\b(?<!ción)|(?<!u)ny|\b(amb|és|això|aquest\w*|sense|també|quan|dins|teu|teva|vols|pots|tens|hi|més|fins|però|així|encara|dels|tots|totes|algú|ningú|avui|demà|jocs?|setman\w+|dies|molt|vegada|fer|per a|els|les|Minuts|Sessions|Resident|estrelles|exemple|Convidat|Compartir i|mitjana|Necessit\w+)\b", re.I)

def main():
    with sync_playwright() as p:
        ca, e1 = recorre(p, 'ca'); es, e2 = recorre(p, 'es')
        b = p.chromium.launch(); pg = b.new_page(viewport={'width': 390, 'height': 844}); pg.goto(APP + '?demo=1&lang=es'); pg.wait_for_timeout(2500)
        demo = pg.inner_text('body'); lang = pg.evaluate('document.documentElement.lang')
        pg.goto(APP + '?demo=1'); pg.wait_for_timeout(1500); lang0 = pg.evaluate('document.documentElement.lang'); b.close()
    iguals = {k: v for k, v in es.items() if k in ca and not IGUALS.match(k)}
    resta = {k: v for k, v in es.items() if CATALA.search(k) and not IGUALS.match(k)} if '--tot' not in sys.argv else {**iguals, **{k: v for k, v in es.items() if CATALA.search(k)}}
    for k, v in sorted(resta.items(), key=lambda x: x[1]): print(f'  [{v[0]}|{v[1]}] {k[:200]}')
    print(len(es), 'textos;', len(resta), 'sospitosos; errors', set(e1 + e2))
    ok = lang == 'es' and lang0 == 'ca' and 'Bona' not in demo and 'Mis juegos' in demo
    print('enllaç demo castellà:', ok, lang, lang0); return 0 if ok and not resta else 1
if __name__ == '__main__': sys.exit(main())
