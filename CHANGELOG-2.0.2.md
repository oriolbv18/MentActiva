# MentA · Registre de canvis · v2.0.2 (3-12-2026)

Base: la 2.0.1. El català continua sent l'idioma inicial de la web i de l'app.

- **Portada en castellà:** `es/index.html` (mentactiva.app/es/), amb botó d'idioma a la capçalera i al menú del mòbil de les dues portades. Textos, captures, vídeo i imatge social en castellà.
- **Com es fa:** `tools/genera-es.py` la genera a partir d'`index.html` amb un diccionari. Si falta traduir un text, s'atura i diu quin. `tools/web-shell.py` i `tools/aplica-domini.py` ja el criden.
- **Captures i vídeo:** `tools/captures-web.py --es`, `tools/grava-video.py --es` i `tools/social-image.py --es` (a `img/web/es/`).
- **L'app:** `app/index.html?lang=es` obre l'app en castellà la primera vegada. Si la persona ja té ajustos, mana el que va triar.
- **No canvia:** les pàgines legals i la 404 només són en català (els enllaços ho diuen).
- **Prova nova:** `tests/web/test_portada_castella.py`.
