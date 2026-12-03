"""Genera la portada en castellà (es/index.html) a partir d'index.html, que és l'original en català.
Tradueix cada text i cada atribut visible (alt, aria-label, content…) amb el diccionari DIC; si en queda cap sense traduir, s'atura i els diu tots:
mai es publica una portada a mitges. També adapta les rutes (../), les captures en castellà (img/web/es/) i els enllaços a l'app (?lang=es).
Ús: python tools/genera-es.py     (tools/web-shell.py i tools/aplica-domini.py ja el criden sols)"""
import html, pathlib, re, sys
try: sys.stdout.reconfigure(encoding='utf-8')
except Exception: pass
ARREL = pathlib.Path(__file__).resolve().parent.parent

# Igual en els dos idiomes
IGUAL = {'MentA', 'JUGAR', 'Bingo', 'Sudoku', 'PDF', 'CSV', 'Cultura general', 'Legal', 'Android (Chrome):', 'iPhone o iPad (Safari):'}

DIC = {
    # capçal de la pàgina
    'MentA · Jocs per mantenir la ment activa': 'MentA · Juegos para mantener la mente activa',
    "Jocs de memòria, atenció, llenguatge, càlcul i lògica, amb un espai a part per a qui cuida. Gratuïta, sense registre i sense connexió.": 'Juegos de memoria, atención, lenguaje, cálculo y lógica, con un espacio aparte para quien cuida. Gratuita, sin registro y sin conexión.',
    "Simple per a l'avi, útil per a qui el cuida. Jocs de memòria, atenció, llenguatge, càlcul i lògica, bingo i jocs per fer amb algú.": 'Simple para el abuelo, útil para quien le cuida. Juegos de memoria, atención, lenguaje, cálculo y lógica, bingo y juegos para hacer con alguien.',
    "L'Elefant de MentA al costat d'un mòbil amb l'app i el títol «Simple per a l'avi, útil per a qui el cuida»": 'El Elefante de MentA junto a un móvil con la app y el título «Simple para el abuelo, útil para quien le cuida»',
    'Jocs per a persones grans i un espai per a qui les cuida. Gratuïta, sense registre i sense connexió.': 'Juegos para personas mayores y un espacio para quien las cuida. Gratuita, sin registro y sin conexión.',
    # capçalera, menú i peu
    'Saltar al contingut': 'Saltar al contenido', 'Principal': 'Principal', 'Com funciona': 'Cómo funciona', 'Jocs': 'Juegos', 'Cuidadors': 'Cuidadores', 'Residències': 'Residencias', 'Preguntes': 'Preguntas', 'Contacte': 'Contacto',
    "Prova l'app": 'Prueba la app', 'Canvia entre tema clar i fosc': 'Cambia entre tema claro y oscuro', 'Obre el menú': 'Abre el menú', 'Menú de la web': 'Menú de la web', 'Tanca el menú': 'Cierra el menú', 'Menú': 'Menú',
    'Demana una demo per a residències': 'Pide una demo para residencias', "Accés ràpid a l'app": 'Acceso rápido a la app',
    "Jocs per mantenir la ment activa i un espai a part per a qui cuida. Un projecte d'Empresa de la UPC (Castelldefels).": 'Juegos para mantener la mente activa y un espacio aparte para quien cuida. Un proyecto de Empresa de la UPC (Castelldefels).',
    'Xarxes socials': 'Redes sociales', 'Producte': 'Producto', 'Espai del cuidador': 'Espacio del cuidador', "Obrir l'app": 'Abrir la app', 'Projecte': 'Proyecto', 'Per a residències': 'Para residencias', 'Qui som': 'Quiénes somos',
    'Preguntes freqüents': 'Preguntas frecuentes', 'Privadesa': 'Privacidad (en catalán)', 'Cookies': 'Cookies (en catalán)', 'Avís legal': 'Aviso legal (en catalán)', 'Condicions i no-diagnòstic': 'Condiciones y no diagnóstico (en catalán)',
    "MentA és una eina d'entreteniment i benestar cognitiu. No és un dispositiu sanitari, no fa diagnòstics i no substitueix un professional de la salut.": 'MentA es una herramienta de entretenimiento y bienestar cognitivo. No es un dispositivo sanitario, no hace diagnósticos y no sustituye a un profesional de la salud.',
    'MentA (MentActiva), versió': 'MentA (MentActiva), versión', 'Torna a dalt': 'Volver arriba',
    # 1. hero
    "Jocs de memòria, atenció, llenguatge, càlcul i lògica. La persona gran comença amb un sol botó gran,": 'Juegos de memoria, atención, lenguaje, cálculo y lógica. La persona mayor empieza con un solo botón grande,',
    '; qui la cuida té el seu espai a part.': '; quien la cuida tiene su espacio aparte.', 'Demana una demo': 'Pide una demo', 'Bon dia': 'Buenos días',
    '. En fase de proves: busquem persones que la provin.': '. En fase de pruebas: buscamos personas que la prueben.',
    'Dades al dispositiu': 'Datos en el dispositivo', 'Funciona sense internet': 'Funciona sin internet', 'Lletra gran i alt contrast': 'Letra grande y alto contraste',
    "Pantalla d'inici de l'app MentA amb el botó JUGAR, «Jugar amb algú» i els accessos a «Els meus jocs» i «Els meus records»": 'Pantalla de inicio de la app MentA con el botón JUGAR, «Jugar con alguien» y los accesos a «Mis juegos» y «Mis recuerdos»',
    "L'Elefant, la mascota de MentA, assegut a sobre del mòbil": 'El Elefante, la mascota de MentA, sentado encima del móvil',
    # 2. fets
    'MentA en quatre fets': 'MentA en cuatro datos', 'jocs': 'juegos', 'de memòria, atenció, llenguatge, càlcul i lògica': 'de memoria, atención, lenguaje, cálculo y lógica', '4 mides de lletra': '4 tamaños de letra',
    'fins a «Gegant», amb mode fosc i alt contrast': 'hasta «Gigante», con modo oscuro y alto contraste', '0 comptes': '0 cuentas', 'es juga com a convidat, sense correu ni contrasenya': 'se juega como invitado, sin correo ni contraseña',
    '0 anuncis': '0 anuncios', "ni compres dins de l'app: és gratuïta": 'ni compras dentro de la app: es gratuita',
    # 3. un dia amb MentA
    'Un dia amb MentA': 'Un día con MentA', 'Un botó gran. Tres jocs. Uns deu minuts.': 'Un botón grande. Tres juegos. Unos diez minutos.', "La persona gran obre l'app i veu el que cal:": 'La persona mayor abre la app y ve lo que hace falta:',
    ". Sense registre ni contrasenyes. La primera vegada, una benvinguda breu l'ajuda a triar la mida de la lletra.": '. Sin registro ni contraseñas. La primera vez, una bienvenida breve le ayuda a elegir el tamaño de la letra.',
    "Pantalla d'inici de l'app a primera hora, amb la salutació «Bon dia» i el botó JUGAR": 'Pantalla de inicio de la app a primera hora, con el saludo «Buenos días» y el botón JUGAR',
    'Bona tarda': 'Buenas tardes', 'Una estona de jocs, a mida.': 'Un rato de juegos, a medida.',
    "19 jocs de 2 a 10 minuts. La dificultat s'adapta sola i la persona només veu reforç positiu. Entre joc i joc, un descans.": '19 juegos de 2 a 10 minutos. La dificultad se adapta sola y la persona solo ve refuerzo positivo. Entre juego y juego, un descanso.',
    'El joc «Troba les parelles» en marxa, amb una parella trobada i una carta girada': 'El juego «Encuentra las parejas» en marcha, con una pareja encontrada y una carta girada',
    'Quan visiten': 'Cuando hay visita', 'Quan arriba el nét, dos tocs.': 'Cuando llega el nieto, dos toques.',
    '«Jugar amb algú»: dues persones i un sol dispositiu, per torns. Un contra l\'altre, junts o amb joc just, perquè cadascú jugui al seu nivell.': '«Jugar con alguien»: dos personas y un solo dispositivo, por turnos. Uno contra otro, juntos o con juego justo, para que cada cual juegue a su nivel.',
    'Pantalla «Jugar amb algú» per triar dos jugadors i el mode de joc': 'Pantalla «Jugar con alguien» para elegir dos jugadores y el modo de juego',
    'Bona nit': 'Buenas noches', 'Qui cuida, a la vista.': 'Quien cuida lo tiene a la vista.',
    "L'espai del cuidador és amb PIN: la persona gran no hi entra per error. Hi ha el resum, l'evolució i les notes. Tot és orientatiu, mai un diagnòstic.": 'El espacio del cuidador tiene PIN: la persona mayor no entra por error. Están el resumen, la evolución y las notas. Todo es orientativo, nunca un diagnóstico.',
    "Espai del cuidador al mòbil amb el resum d'una persona d'exemple": 'Espacio del cuidador en el móvil con el resumen de una persona de ejemplo', 'Dades fictícies de demostració.': 'Datos ficticios de demostración.',
    # 4. demo
    'Ara,': 'Ahora,', 'prova-la': 'pruébala', 'tu.': 'tú.', "Aquesta és l'app de debò, en mode demostració: res del que facis es desa.": 'Esta es la app de verdad, en modo demostración: nada de lo que hagas se guarda.',
    'Prem': 'Pulsa', 'i prova un joc.': 'y prueba un juego.', 'Obre «Jugar amb algú» per veure com juguen dues persones amb un sol dispositiu.': 'Abre «Jugar con alguien» para ver cómo juegan dos personas con un solo dispositivo.',
    'Mira «Com vaig» per veure com queden els resultats.': 'Mira «Cómo voy» para ver cómo quedan los resultados.', 'Obre-la a pantalla completa': 'Ábrela a pantalla completa',
    "Portada de la demostració: pantalla d'inici de l'app": 'Portada de la demostración: pantalla de inicio de la app', 'Prova-la aquí': 'Pruébala aquí', 'Surt de la demostració': 'Sal de la demostración', 'Obre la demostració': 'Abre la demostración',
    # 5. jocs
    'de memòria, atenció, llenguatge, càlcul i lògica.': 'de memoria, atención, lenguaje, cálculo y lógica.', "Captures reals de l'app, amb cada joc ja en marxa.": 'Capturas reales de la app, con cada juego ya en marcha.',
    'Filtra els jocs per àrea': 'Filtra los juegos por área', 'Jocs anteriors': 'Juegos anteriores', 'Jocs següents': 'Juegos siguientes',
    'Aparador dels 19 jocs: llisca en horitzontal, arrossega o fes servir les fletxes ← →': 'Escaparate de los 19 juegos: desliza en horizontal, arrastra o usa las flechas ← →',
    'Memòria': 'Memoria', 'Atenció': 'Atención', 'Llenguatge': 'Lenguaje', 'Càlcul': 'Cálculo', 'Lògica': 'Lógica', '2 jugadors': '2 jugadores',
    'Recorda la lletra': 'Recuerda la letra', 'Recorda la lletra de fa uns instants': 'Recuerda la letra de hace unos instantes', 'Quants en recordes?': '¿Cuántos recuerdas?', 'Memoritza i repeteix números': 'Memoriza y repite números',
    'Què falta aquí?': '¿Qué falta aquí?', 'Memòria visual': 'Memoria visual', 'Troba les parelles': 'Encuentra las parejas', 'Troba les cartes iguals': 'Encuentra las cartas iguales', 'Recorda la seqüència': 'Recuerda la secuencia',
    'Repeteix el patró de colors': 'Repite el patrón de colores', 'La Tertúlia': 'La Tertulia', 'Colors i paraules': 'Colores y palabras', 'Toca el color de la tinta, no el de la paraula': 'Toca el color de la tinta, no el de la palabra',
    'Sopa de lletres': 'Sopa de letras', 'Troba les paraules amagades': 'Encuentra las palabras escondidas', 'Línia i bingo per a dos': 'Línea y bingo para dos', "Troba l'intrús": 'Encuentra el intruso',
    'Quina paraula no és del grup?': '¿Qué palabra no es del grupo?', 'Refranys populars': 'Refranes populares', 'Completa les dites': 'Completa los dichos', 'Endevina la paraula': 'Adivina la palabra',
    'Endevina la paraula amb pistes': 'Adivina la palabra con pistas', 'Mots encreuats': 'Crucigramas', 'Escriu les paraules amb les pistes': 'Escribe las palabras con las pistas', 'Què va amb què?': '¿Qué va con qué?',
    'Uneix les paraules que van juntes': 'Une las palabras que van juntas', 'Comptes de cada dia': 'Cuentas de cada día', 'Sumes, restes i el canvi de la compra': 'Sumas, restas y el cambio de la compra', 'Completa la sèrie': 'Completa la serie',
    'Números, dies, mesos i lletres': 'Números, días, meses y letras', 'Completa la graella sense repetir números': 'Completa la cuadrícula sin repetir números', 'Dòmino': 'Dominó', "Contra l'ordinador": 'Contra el ordenador', 'Dames': 'Damas',
    'Un bingo que sembla un bingo': 'Un bingo que parece un bingo', 'Bingo de 90 boles amb cartró de 3 files i 9 columnes, premi de': 'Bingo de 90 bolas con cartón de 3 filas y 9 columnas, premio de', 'línia': 'línea', 'i després': 'y después', 'bingo': 'bingo',
    ", i el taulell de l'1 al 90. Tu cantes": ', y el tablero del 1 al 90. Tú cantas', 'LÍNIA!': '¡LÍNEA!', 'o': 'o', 'BINGO!': '¡BINGO!', "i l'app comprova que és veritat.": 'y la app comprueba que es verdad.',
    "Tres nivells d'ajuda: marco tot, amb ajuda o automàtic.": 'Tres niveles de ayuda: marco todo, con ayuda o automático.', 'Fins a 4 cartrons i rivals virtuals que canten línia i bingo.': 'Hasta 4 cartones y rivales virtuales que cantan línea y bingo.',
    'Velocitat lenta, normal o ràpida, o bola manual.': 'Velocidad lenta, normal o rápida, o bola manual.', 'Sense diners ni apostes: només per passar-ho bé.': 'Sin dinero ni apuestas: solo para pasarlo bien.',
    'Partida de Bingo amb el cartró, els botons LÍNIA i BINGO i la bola cantada': 'Partida de Bingo con el cartón, los botones LÍNEA y BINGO y la bola cantada',
    'Jugar amb algú': 'Jugar con alguien', "Quan el nét arriba a casa de l'àvia: dos tocs i ja juguen, sense escriure res. Un sol dispositiu, per torns.": 'Cuando el nieto llega a casa de la abuela: dos toques y ya juegan, sin escribir nada. Un solo dispositivo, por turnos.',
    "Un contra l'altre": 'Uno contra otro', 'Partides de dos jugadors o «Duel de puntuació».': 'Partidas de dos jugadores o «Duelo de puntuación».', 'Junts': 'Juntos', 'Sumen punts entre els dos, sense competir.': 'Suman puntos entre los dos, sin competir.',
    'Joc just': 'Juego justo', 'Cadascú pot jugar a un nivell diferent perquè sigui just per als dos.': 'Cada cual puede jugar a un nivel diferente para que sea justo para los dos.',
    # 6. cuidador i residències
    'Informació clara, sense alarmes.': 'Información clara, sin alarmas.', 'Un espai amb PIN per veure com va cada persona. Tot és orientatiu, mai un diagnòstic.': 'Un espacio con PIN para ver cómo va cada persona. Todo es orientativo, nunca un diagnóstico.',
    '4 setmanes anteriors': '4 semanas anteriores', 'Aquesta setmana': 'Esta semana', 'Semàfor transparent': 'Semáforo transparente',
    'Compara cada persona amb ella mateixa (les 4 setmanes anteriors), mai amb una norma. Només avisa si hi ha un canvi sostingut i prou dades. Les regles són visibles.': 'Compara a cada persona consigo misma (las 4 semanas anteriores), nunca con una norma. Solo avisa si hay un cambio sostenido y datos suficientes. Las reglas son visibles.',
    'Visualització amb dades fictícies.': 'Visualización con datos ficticios.', "Gràfic d'exemple amb la precisió setmanal durant 8 setmanes, dades fictícies": 'Gráfico de ejemplo con la precisión semanal durante 8 semanas, datos ficticios',
    "L'evolució, setmana a setmana": 'La evolución, semana a semana', 'Gràfics amb notes: anota «avui estava cansada» i surt sobre el gràfic.': 'Gráficos con notas: anota «hoy estaba cansada» y sale sobre el gráfico.', 'Dades fictícies.': 'Datos ficticios.',
    'Amb PIN': 'Con PIN', 'La persona gran no hi entra per error. No és seguretat forta, i ho diem.': 'La persona mayor no entra por error. No es seguridad fuerte, y lo decimos.',
    'Informe i exportació': 'Informe y exportación', 'Informe de progrés en PDF per compartir amb qui vulguis, i exportació en CSV.': 'Informe de progreso en PDF para compartir con quien quieras, y exportación en CSV.',
    "Registre d'accés": 'Registro de acceso', 'Amb consentiment': 'Con consentimiento',
    "Una pantalla clara per demanar si la persona (o la família o tutor) hi està d'acord, i un registre de qui ha vist les dades.": 'Una pantalla clara para preguntar si la persona (o la familia o tutor) está de acuerdo, y un registro de quién ha visto los datos.',
    'Una tauleta, diversos residents': 'Una tableta, varios residentes',
    'Per a residències i centres de dia: cada resident toca la seva foto i juga amb el seu perfil, i el professional té una vista de tota la planta. Informes en PDF, exportació en CSV i mode quiosc a pantalla completa.': 'Para residencias y centros de día: cada residente toca su foto y juega con su perfil, y el profesional tiene una vista de toda la planta. Informes en PDF, exportación en CSV y modo quiosco a pantalla completa.',
    'Captures amb dades fictícies de demostració: cap persona és real.': 'Capturas con datos ficticios de demostración: ninguna persona es real.',
    'Si el vostre centre té interès a provar-la en un pilot, parlem-ne. Sense preus ni compromís: volem aprendre de com es fa servir de debò.': 'Si a vuestro centro le interesa probarla en un piloto, hablemos. Sin precios ni compromiso: queremos aprender de cómo se usa de verdad.',
    "Panell de planta d'una residència amb el semàfor de cada resident": 'Panel de planta de una residencia con el semáforo de cada residente',
    "Selector de residents a la tauleta: una icona i un nom per a cada resident d'exemple": 'Selector de residentes en la tableta: un icono y un nombre para cada residente de ejemplo',
    'Això no és un diagnòstic.': 'Esto no es un diagnóstico.',
    'Els indicadors mesuren el rendiment en uns jocs, no la salut. MentA no és un dispositiu sanitari. Si observeu canvis que us preocupen, consulteu un professional de la salut.': 'Los indicadores miden el rendimiento en unos juegos, no la salud. MentA no es un dispositivo sanitario. Si observáis cambios que os preocupan, consultad a un profesional de la salud.',
    # 7. enfocament i preguntes
    'No prevé, no cura ni diagnostica.': 'No previene, no cura ni diagnostica.', 'estimula, exercita i ajuda a mantenir-se actiu': 'estimula, ejercita y ayuda a mantenerse activo',
    '. El que mesurem és com es juga, i només en comparació amb la mateixa persona.': '. Lo que medimos es cómo se juega, y solo en comparación con la misma persona.',
    'Les dades de salut són especialment sensibles: per això no surten del dispositiu si no ho decideix qui les gestiona.': 'Los datos de salud son especialmente sensibles: por eso no salen del dispositivo si no lo decide quien los gestiona.',
    'Sense comptes ni servidors: tot es queda al dispositiu.': 'Sin cuentas ni servidores: todo se queda en el dispositivo.', 'Exportes o esborres les dades quan vulguis.': 'Exportas o borras los datos cuando quieras.',
    'El text és Atkinson Hyperlegible, una tipografia del Braille Institute pensada per a la baixa visió.': 'El texto es Atkinson Hyperlegible, una tipografía del Braille Institute pensada para la baja visión.',
    'Versió': 'Versión', ', en fase de proves.': ', en fase de pruebas.', 'Llegeix la política de privadesa': 'Lee la política de privacidad (en catalán)',
    'Quant costa?': '¿Cuánto cuesta?', 'MentA és gratuïta i no té publicitat.': 'MentA es gratuita y no tiene publicidad.', 'Cal registrar-se?': '¿Hay que registrarse?',
    'No. Pots jugar com a convidat o crear perfils locals (un per a cada persona de casa) sense correu ni contrasenya.': 'No. Puedes jugar como invitado o crear perfiles locales (uno para cada persona de casa) sin correo ni contraseña.',
    'On es guarden les dades?': '¿Dónde se guardan los datos?', 'Només al dispositiu. No hi ha servidor. Pots fer una còpia de seguretat i recuperar-la en un altre dispositiu.': 'Solo en el dispositivo. No hay servidor. Puedes hacer una copia de seguridad y recuperarla en otro dispositivo.',
    'Funciona sense internet?': '¿Funciona sin internet?', "Sí. Un cop oberta, funciona sense connexió. Si l'instal·les a la pantalla d'inici, s'obre com qualsevol altra app.": 'Sí. Una vez abierta, funciona sin conexión. Si la instalas en la pantalla de inicio, se abre como cualquier otra app.',
    'Serveix per prevenir o diagnosticar res?': '¿Sirve para prevenir o diagnosticar algo?',
    "No. MentA és una eina d'entreteniment i benestar cognitiu. No és un dispositiu sanitari ni fa diagnòstics. Si us preocupa la memòria, consulteu un professional de la salut.": 'No. MentA es una herramienta de entretenimiento y bienestar cognitivo. No es un dispositivo sanitario ni hace diagnósticos. Si os preocupa la memoria, consultad a un profesional de la salud.',
    'Com la instal·lo?': '¿Cómo la instalo?', "obre l'app i tria «Instal·la l'app».": 'abre la app y elige «Instalar aplicación».', "botó «Comparteix» i «Afegeix a la pantalla d'inici».": 'botón «Compartir» y «Añadir a pantalla de inicio».', 'Ordinador:': 'Ordenador:',
    "la icona d'instal·lació a la barra d'adreces. La instal·lació només funciona quan l'app està publicada amb un enllaç https.": 'el icono de instalación en la barra de direcciones. La instalación solo funciona cuando la app está publicada con un enlace https.',
    'Qui hi ha darrere?': '¿Quién hay detrás?',
    "És un projecte d'Empresa de la UPC (Castelldefels). Encara és una versió de proves: ens agradaria que la provessin persones grans i cuidadors reals i que ens diguessin què millorar.": 'Es un proyecto de Empresa de la UPC (Castelldefels). Todavía es una versión de pruebas: nos gustaría que la probaran personas mayores y cuidadores reales y que nos dijeran qué mejorar.',
    # 8. contacte
    'Parlem-ne.': 'Hablemos.',
    "MentA és un projecte d'Empresa de la UPC (Castelldefels). Encara no hi ha dades d'ús ni opinions publicades, i no n'inventem. Busquem persones grans i cuidadors que la provin, i residències que vulguin una demo.": 'MentA es un proyecto de Empresa de la UPC (Castelldefels). Todavía no hay datos de uso ni opiniones publicadas, y no los inventamos. Buscamos personas mayores y cuidadores que la prueben, y residencias que quieran una demo.',
    'Contacte i xarxes socials': 'Contacto y redes sociales', 'Nom': 'Nombre', 'Correu': 'Correo', 'Motiu': 'Motivo', "Vull provar l'app": 'Quiero probar la app', 'Demo per a una residència o centre': 'Demo para una residencia o centro',
    'Tinc un suggeriment': 'Tengo una sugerencia', 'Un altre motiu': 'Otro motivo', 'Missatge': 'Mensaje', 'No ho omplis': 'No lo rellenes', "Accepto que feu servir aquestes dades només per respondre'm.": 'Acepto que uséis estos datos solo para responderme.',
    'Envia': 'Enviar', 'També per correu:': 'También por correo:', 'Estem preparant el contacte': 'Estamos preparando el contacto',
    "Encara no tenim un correu públic. Mentrestant, pots enviar-nos el que en penses des de l'app.": 'Todavía no tenemos un correo público. Mientras tanto, puedes enviarnos lo que piensas desde la app.', "Envia feedback des de l'app": 'Enviar comentarios desde la app',
    # 9. final
    "L'Elefant de MentA saludant": 'El Elefante de MentA saludando', 'Cinc minuts són prou per començar.': 'Cinco minutos bastan para empezar.', 'Sense registre i sense compromís.': 'Sin registro y sin compromiso.', "Obre l'app": 'Abre la app',
    # dades estructurades
    'Web (Android, iOS, ordinador)': 'Web (Android, iOS, ordenador)',
    "Jocs de memòria, atenció, llenguatge, càlcul i lògica per a persones grans, amb un espai a part per a qui les cuida.": 'Juegos de memoria, atención, lenguaje, cálculo y lógica para personas mayores, con un espacio aparte para quien las cuida.',
}
TITOL_H1 = ('Simple', 'para', 'el', 'abuelo,', 'útil', 'para', 'quien', 'le', 'cuida')
ATRIBUTS = ('alt', 'aria-label', 'title', 'placeholder')
META = re.compile(r'<meta (?:name="(?:description|twitter:title|twitter:description)"|property="og:(?:title|description|image:alt)") content="([^"]*)"')


def genera():
    t = (ARREL / 'index.html').read_bytes().decode('utf-8'); crlf = '\r\n' in t; t = t.replace('\r\n', '\n'); falten = []

    IGUALS = IGUAL | set(TITOL_H1)

    def trad(s):
        net = re.sub(r'\s+', ' ', html.unescape(s)).strip()
        if not re.search(r'[A-Za-zÀ-ÿ]', net) or net in IGUALS: return s
        m = re.fullmatch(r'Captura del joc «(.+)» en marxa', net)
        es = f'Captura del juego «{html.unescape(trad(m.group(1)))}» en marcha' if m else DIC.get(net)
        if es is None: falten.append(net); return s
        es = html.escape(es, quote=False).replace('"', '&quot;')
        return re.match(r'\s*', s).group(0) + es + re.search(r'\s*$', s).group(0)

    # blocs que es tracten sencers
    t = re.sub(r'<!--(?!/?SHELL|/?LD).*?-->\n?', '', t, flags=re.S)                                  # els comentaris són notes internes en català
    t = re.sub(r'(<h1 id="titolHero">).*?(</h1>)', lambda m: m.group(1) + ' '.join(f'<span class="par"><span style="--i:{i}">{w}</span></span>' for i, w in enumerate(TITOL_H1)) + m.group(2), t, count=1, flags=re.S)
    t = t.replace('<a class="l-idioma" href="es/index.html" lang="es" hreflang="es"><span class="llarg">Castellano</span><span class="curt">ES</span></a>', '@@IDIOMA@@').replace('<a href="es/index.html" lang="es" hreflang="es">Castellano</a>', '@@IDIOMA_MENU@@')
    if t.count('@@IDIOMA@@') != 1 or t.count('@@IDIOMA_MENU@@') != 1: sys.exit("✗ no trobo el selector d'idioma a index.html: executa abans tools/web-shell.py")
    t = re.sub(r'<!--/?SHELL:\w+-->\n?', '', t)
    ld = re.search(r'<!--LD-->(.*?)<!--/LD-->', t, re.S).group(1)
    for k in ('Web (Android, iOS, ordinador)', "Jocs de memòria, atenció, llenguatge, càlcul i lògica per a persones grans, amb un espai a part per a qui les cuida."): ld = ld.replace(k, DIC[k])
    ld = re.sub(r'("inLanguage":)"ca"', r'\1"es"', ld); ld = re.sub(r'("url":"https://[^"/]+/)"', r'\1es/"', ld)
    t = re.sub(r'<!--LD-->.*?<!--/LD-->', '@@LD@@', t, flags=re.S)
    guarda = []                                                                                        # scripts i estils: no es tradueixen

    def desa(m): guarda.append(m.group(0)); return f'@@BLOC{len(guarda) - 1}@@'
    t = re.sub(r'<script\b.*?</script>|<symbol\b.*?</symbol>', desa, t, flags=re.S)

    # textos i atributs
    t = META.sub(lambda m: m.group(0).replace('content="' + m.group(1) + '"', 'content="' + trad(m.group(1)) + '"'), t)
    t = re.sub(r'(<[^!/][^>]*>)', lambda m: re.sub(r' (' + '|'.join(ATRIBUTS) + r')="([^"]+)"', lambda a: f' {a.group(1)}="{trad(a.group(2))}"', m.group(1)), t)
    t = re.sub(r'>([^<>]+)<', lambda m: '>' + (m.group(1) if '@@' in m.group(1) else trad(m.group(1))) + '<', t)
    if falten: sys.exit('✗ portada en castellà: falta traduir aquests textos a tools/genera-es.py (DIC):\n   ' + '\n   '.join(dict.fromkeys(falten)))

    # rutes: la pàgina viu a es/, les captures en castellà a img/web/es/ i l'app s'obre en castellà
    def ruta(u):
        if not re.match(r'(app|web|img|legal)/', u): return u
        if u.startswith('img/web/'):
            es = 'img/web/es/' + u[len('img/web/'):]
            if (ARREL / es).exists(): u = es
        if u.startswith('app/index.html'):
            u = u.replace('?demo=1', '?demo=1&amp;lang=es') if '?demo=1' in u else u.replace('app/index.html', 'app/index.html?lang=es')
        return '../' + u
    t = re.sub(r' (href|src|data-webm|data-mp4)="([^"]+)"', lambda m: f' {m.group(1)}="{ruta(m.group(2))}"', t)
    t = re.sub(r' srcset="([^"]+)"', lambda m: ' srcset="' + ', '.join(' '.join([ruta(x.split()[0])] + x.split()[1:]) for x in m.group(1).split(',')) + '"', t)
    t = t.replace('<html lang="ca" data-tema="clar" data-arrel="">', '<html lang="es" data-tema="clar" data-arrel="../">')
    t = re.sub(r'(<link rel="canonical" href="(?:https://[^"/]+/)?)" data-domini="/"', lambda m: m.group(1) + ('es/' if 'https' in m.group(1) else '') + '" data-domini="/es/"', t)
    t = re.sub(r'(<meta property="og:url" content="(?:https://[^"/]+/)?)" data-domini="/"', lambda m: m.group(1) + ('es/' if 'https' in m.group(1) else '') + '" data-domini="/es/"', t)
    t = t.replace('<meta property="og:locale" content="ca_ES">', '<meta property="og:locale" content="es_ES">').replace('<meta property="og:locale:alternate" content="es_ES">', '<meta property="og:locale:alternate" content="ca_ES">')
    if (ARREL / 'img' / 'web' / 'es' / 'social-1200x630.png').exists(): t = t.replace('app/img/social-1200x630.png', 'img/web/es/social-1200x630.png')
    t = t.replace(' data-domini-rel="', ' data-domini-rel="../')
    for i, b in enumerate(guarda):
        b = re.sub(r' src="([^"]+)"', lambda m: f' src="{ruta(m.group(1))}"', b).replace("l.href = 'app/fonts/'", "l.href = '../app/fonts/'")
        b = re.sub(r'/\* Abans del primer pintat.*?\*/|/\* Precàrrega.*?\*/', '', b, flags=re.S)
        t = t.replace(f'@@BLOC{i}@@', b)
    t = t.replace('@@LD@@', ld)
    t = t.replace('@@IDIOMA@@', '<a class="l-idioma" href="../index.html" lang="ca" hreflang="ca"><span class="llarg">Català</span><span class="curt">CA</span></a>').replace('@@IDIOMA_MENU@@', '<a href="../index.html" lang="ca" hreflang="ca">Català</a>')
    t = t.replace('<!DOCTYPE html>\n', "<!DOCTYPE html>\n<!-- Generat per tools/genera-es.py a partir d'index.html. No l'editis a mà. -->\n", 1)
    (ARREL / 'es').mkdir(exist_ok=True); (ARREL / 'es' / 'index.html').write_bytes((t.replace('\n', '\r\n') if crlf else t).encode('utf-8')); print('   es' + '/index.html')


if __name__ == '__main__': genera()
