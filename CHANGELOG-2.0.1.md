# MentA · Registre de canvis · v2.0.1 (3-12-2026)

Base: la 2.0. El català continua sent l'idioma inicial de l'app.

- **Demostració en castellà:** `?demo=1&lang=es` obre la demostració en castellà (codis QR del pitch). `?demo=1` continua en català, i dins de l'app es pot canviar d'idioma.
- **Castellà complet:** s'han traduït els textos que havien quedat en català: espai del cuidador, gràfics, panell de residència, jugador convidat, noms de jocs a l'informe en PDF i resum per a la família (text i targeta). Diccionari nou: `app/js/i18n/es-5-cuidador.js`.
- **Prova nova:** `tests/v201/test_castella_tot.py` recorre l'app en els dos idiomes i diu si queda català quan s'ha triat el castellà.
