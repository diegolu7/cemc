from expansion import CALCULATORS, GUIDES
from pathlib import Path
from html import escape
from urllib.parse import urlsplit
import json
import os

origin = os.environ.get('SITE_ORIGIN', 'https://cualesmicuil.com.ar').rstrip('/')
dist = Path('dist')
anses = 'https://www.argentina.gob.ar/servicio/solicitar-constancia-de-cuil'
anses_form = 'https://servicioswww.anses.gob.ar/C2-ConstaCUIL'
anses_cta = f'<a href="{anses_form}" target="_blank" rel="noopener noreferrer" aria-label="Solicitar constancia de CUIL en ANSES (abre en una pestaña nueva)">Solicitar constancia de CUIL</a>'
obtener = 'https://www.argentina.gob.ar/servicio/obtener-cuil'
arca = 'https://www.arca.gob.ar/buscador-consultas-publicas/'
cdi_general = 'https://www.arca.gob.ar/inscripcion/cuit-cdi/'
norma = 'https://www.argentina.gob.ar/normativa/nacional/norma-350568'
conjunta = 'https://www.argentina.gob.ar/normativa/nacional/resoluci%C3%B3n-5007-2021-350854'
tools = {
    'calculadora-cuil': ('Calcular CUIL por DNI', 'Con el DNI podés calcular posibles CUIL. La constancia oficial de ANSES confirma cuál te asignaron.'),
    'calculadora-cuit': ('Calculadora de CUIT', 'Calculá posibles CUIT personales por DNI o el dígito verificador de una base de CUIT conocida.'),
    'validar-cuil': ('Validar CUIL online', 'Comprobá los 11 dígitos de un CUIL y consultá si su prefijo está contemplado en la herramienta.'),
    'validar-cuit': ('Validar CUIT online', 'Verificá el dígito de control de una CUIT personal o societaria y revisá su prefijo.'),
}
guides = {
 'constancia-cuil': ('Cómo descargar la constancia de CUIL de ANSES', 'La constancia de CUIL acredita el número que te asignó ANSES. Podés descargarla gratis desde el formulario oficial.',
  '<h2>Cómo descargar la constancia</h2><p><a href="https://servicioswww.anses.gob.ar/C2-ConstaCUIL" target="_blank" rel="noopener noreferrer">Abrir el formulario oficial de ANSES</a>.</p><ol><li>Abrí el trámite oficial y elegí la opción para descargar la constancia.</li><li>Completá tus datos tal como figuran en el DNI.</li><li>Descargá o imprimí el comprobante que devuelve ANSES.</li></ol><h2>Si no encontrás tu CUIL</h2><p>Revisá que los datos coincidan con tu documento. Si el formulario sigue sin encontrarlo, consultá a ANSES. Si tu duda es un posible error al copiar los 11 dígitos, podés <a href="/validar-cuil/">validar el formato y el dígito verificador</a>. Si necesitás la asignación, consultá <a href="/cuil-menores/">el trámite para menores</a> o <a href="/cuil-extranjeros/">los requisitos para extranjeros</a>.</p>', anses, 'Solicitar constancia de CUIL'),
 'constancia-cuit': ('Constancia de CUIT en ARCA', 'La constancia de inscripción de ARCA permite consultar datos de identificación e inscripción tributaria.',
  '<h2>Cómo consultar la constancia</h2><ol><li>Abrí el buscador de consultas públicas de ARCA.</li><li>Elegí «Constancia de inscripción».</li><li>Completá la CUIT y los controles que indique el servicio. Descargá o imprimí la constancia disponible.</li></ol><h2>Si todavía no tenés CUIT</h2><p>Consultá las opciones de alta en <a href="https://www.arca.gob.ar/inscripcion/cuit-cdi/">Inscripción de CUIT y CDI de ARCA</a>. Para revisar un número antes de ingresarlo podés <a href="/validar-cuit/">validar el dígito verificador</a>.</p>', arca, 'Buscador de consultas públicas de ARCA'),
 'diferencia-cuil-cuit-cdi': ('Diferencia entre CUIL, CUIT y CDI', 'El CUIL identifica a personas en trámites laborales y de seguridad social. La CUIT identifica a contribuyentes. La CDI sirve para determinadas operaciones que requieren identificación.',
  '<div class="table-wrap"><table><thead><tr><th>Clave</th><th>Organismo</th><th>Uso habitual</th></tr></thead><tbody><tr><th scope="row">CUIL</th><td>ANSES</td><td>Empleo, aportes y prestaciones.</td></tr><tr><th scope="row">CUIT</th><td>ARCA</td><td>Inscripción tributaria y facturación.</td></tr><tr><th scope="row">CDI</th><td>ARCA</td><td>Identificación para operaciones específicas, según el trámite.</td></tr></tbody></table></div><h2>Qué constancia pedir</h2><p>Si te piden el CUIL para empezar un trabajo, consultá la <a href="/constancia-cuil/">constancia de ANSES</a>. Para acreditar inscripción tributaria, consultá la <a href="/constancia-cuit/">constancia de ARCA</a>. Cuando una entidad pida una CDI, verificá el motivo y los requisitos en la <a href="/cdi/">guía de CDI</a>.</p>', conjunta, 'Resolución Conjunta 5007/2021'),
 'prefijos-cuil': ('Prefijos del CUIL', 'Los prefijos 20, 23, 24 y 27 están contemplados para personas humanas. Los nuevos prefijos se asignan de forma aleatoria y genérica, sin codificar el género.',
  '<h2>Cómo se lee un CUIL</h2><p>El formato típico es <strong>XX-XXXXXXXX-X</strong>. Los dos primeros dígitos forman el prefijo y el último es el dígito de control. Podés explorar las variantes según tu DNI en la <a href="/calculadora-cuil/">calculadora</a>.</p><h2>Qué cambió en 2021</h2><p>La Resolución 286/2021 dispuso la asignación aleatoria de los nuevos prefijos. La Resolución Conjunta 5007/2021 extendió el criterio a otras claves de personas humanas. Para saber qué número te asignaron, usá tu <a href="/constancia-cuil/">constancia oficial</a>.</p>', norma, 'Resolución 286/2021 del Ministerio de Trabajo'),
 'cuil-extranjeros': ('CUIL para extranjeros', 'ANSES gestiona el CUIL para quienes necesitan trabajar en relación de dependencia en Argentina. La documentación depende de la edad y de si ya tenés DNI argentino.',
  '<h2>Si ya tenés DNI</h2><p>Presentá el DNI para extranjero o naturalizado si necesitás gestionar la asignación. Si tu número ya está asignado, primero probá descargar la <a href="/constancia-cuil/">constancia oficial de CUIL</a>.</p><h2>Si todavía no tenés DNI</h2><p>Consultá la documentación migratoria que corresponde a tu situación y acercate a ANSES. Si ya tenías un CUIL provisorio y obtuviste el DNI, consultá cómo unificar los registros.</p>', obtener, 'Obtener CUIL y consultar requisitos'),
 'cuil-menores': ('CUIL para menores de edad', 'El CUIL suele generarse automáticamente al inscribir a un menor en el Registro Nacional de las Personas.',
  '<h2>Cómo obtener la constancia</h2><p>Si el menor ya tiene DNI y CUIL asignado, probá con el <a href="/constancia-cuil/">formulario oficial de constancia</a>.</p><h2>Qué llevar si necesitás gestionar el alta</h2><p>La ficha oficial indica partida de nacimiento, DNI del menor y DNI de los padres para menores argentinos. Si el menor es extranjero o la representación tiene particularidades, consultá los requisitos correspondientes antes de ir.</p>', obtener, 'Obtener CUIL y consultar documentación'),
 'cdi': ('Qué es la CDI y cómo tramitarla', 'La Clave de Identificación (CDI) permite identificar a quienes la necesitan para determinadas operaciones y carecen de otra clave aplicable.',
  '<h2>Cuándo consultar por una CDI</h2><p>Si una entidad te solicita una identificación para una operación específica y no contás con CUIT o CUIL, verificá si corresponde solicitar una CDI.</p><h2>Cómo iniciar el trámite</h2><p>Entrá a la sección CUIT y CDI de ARCA, elegí la solicitud de CDI y revisá los requisitos según seas persona humana o jurídica, residente o del exterior. Prepará la documentación que corresponda antes de iniciar la gestión.</p>', cdi_general, 'CUIT y CDI en ARCA'),
}
guides.update({
 'certificacion-negativa': (
   'Certificación Negativa de ANSES',
   'Obtené gratis la Certificación Negativa de ANSES con tu CUIL y el período que necesitás acreditar. El comprobante tiene una vigencia de 30 días.',
   '<h2>Qué acredita</h2><p>Según el período consultado, el comprobante informa si no registrás determinadas prestaciones, declaraciones laborales u otros registros que controla ANSES. También indica si figurás en el Monotributo Social.</p>'
   '<h2>Qué necesitás</h2><p>Tené a mano tu CUIL confirmado y el período que te pide la entidad que solicita el comprobante. Si tenés dudas sobre tu número, revisá tu <a href="/constancia-cuil/">constancia de CUIL</a>.</p>'
   '<h2>Cómo obtenerla</h2><ol><li>Abrí la ficha oficial y elegí «Consultar en línea».</li><li>Completá tu CUIL y el período solicitado en ANSES.</li><li>Si el sistema emite el comprobante, descargalo o imprimilo.</li></ol>'
   '<h2>Preguntas frecuentes</h2><details><summary>¿Se puede pedir desde mi ANSES?</summary><p>Sí. Podés ingresar a mi ANSES con tu CUIL y Clave de la Seguridad Social.</p></details><details><summary>¿Qué hago si ANSES no emite el comprobante?</summary><p>Revisá el mensaje del sistema y el período ingresado. Si un registro que aparece en la consulta te parece incorrecto, consultá a ANSES.</p></details>',
   'https://www.argentina.gob.ar/node/57742', 'Consultar la Certificación Negativa'),
 'codem': (
   'CODEM de ANSES: consultá tu obra social',
   'Consultá qué obra social figura en ANSES y obtené gratis el Comprobante de Empadronamiento (CODEM) con tu DNI o CUIL.',
   '<h2>Para qué sirve el CODEM</h2><p>El comprobante identifica la obra social que figura en el padrón de ANSES y puede incluir los datos del titular y su grupo familiar registrado.</p>'
   '<h2>Qué necesitás</h2><p>Tené a mano tu DNI o CUIL. Ingresá esos datos únicamente en el portal oficial.</p>'
   '<h2>Cómo consultar tu obra social</h2><ol><li>Abrí la ficha oficial de CODEM e ingresá a la consulta.</li><li>Completá el DNI o CUIL según te pida el formulario.</li><li>Revisá la obra social que figura y descargá o imprimí la constancia.</li></ol>'
   '<h2>Preguntas frecuentes</h2><details><summary>¿Qué hago si la obra social que figura es incorrecta?</summary><p>Consultá a ANSES cómo actualizar el padrón según tu situación y qué documentación te van a pedir.</p></details><details><summary>¿CODEM y constancia de CUIL son lo mismo?</summary><p>El CODEM acredita el empadronamiento en la obra social. La constancia de CUIL acredita tu número de identificación laboral.</p></details>',
   'https://www.argentina.gob.ar/servicio/consultar-tu-obra-social-codem-comprobante-de-empadronamiento', 'Consultar obra social y obtener el CODEM'),
})

for slug, (title, desc, requirements, instructions, question, answer, source, label) in GUIDES.items():
    steps_html = ''.join(f'<li>{instruction}</li>' for instruction in instructions)
    guides[slug] = (title, desc,
        f'<h2>Qué necesitás</h2><p>{requirements}</p><h2>Cómo hacerlo</h2><ol>{steps_html}</ol>'
        f'<h2>Preguntas frecuentes</h2><details><summary>{question}</summary><p>{answer}</p></details>',
        source, label)

info = {
 'sobre-nosotros': ('Sobre CualEsMiCuil', 'CualEsMiCuil es un sitio independiente para calcular y validar identificadores argentinos, con guías que remiten a los organismos que los emiten.', '<p>El motor usa módulo 11 y funciona en el navegador. Las constancias y la confirmación de un número asignado se obtienen en el organismo correspondiente.</p><p>Leé la <a href="/politica-editorial/">política editorial</a> para conocer nuestros criterios y fuentes.</p>'),
 'contacto': ('Contacto y correcciones', 'Consultá el canal adecuado según se trate del sitio o de un trámite oficial.', '<h2>Sobre este sitio</h2><p>El canal de contacto editorial todavía está pendiente de habilitación.</p><h2>Sobre tu CUIL o CUIT</h2><p>Para registros y constancias, usá los canales de <a href="https://www.argentina.gob.ar/anses/consultas">ANSES</a> o <a href="https://www.arca.gob.ar/">ARCA</a>. Evitá compartir tu DNI o identificador por canales informales.</p>'),
 'privacidad': ('Política de privacidad', 'Los números que ingresás en las herramientas se procesan en tu navegador.', '<p>El código de las herramientas no envía los números ingresados ni los resultados al servidor, no los añade a las URLs y no los guarda en almacenamiento local. La opción Copiar escribe el resultado en el portapapeles cuando la usás.</p><h2>Analítica del sitio</h2><p>Usamos Google Analytics 4 mediante Google Tag Manager para medir visitas a todas las páginas. La etiqueta se inicia con el envío de datos de usuarios para publicidad deshabilitado. Microsoft Clarity nos ayuda a entender cómo se navega por el sitio. Los formularios de las herramientas y sus resultados están enmascarados para Clarity.</p><p>El alojamiento puede procesar datos técnicos de conexión para servir el sitio. Los portales oficiales enlazados aplican sus propias políticas.</p>'),
 'cookies': ('Política de cookies', 'Google Analytics y Microsoft Clarity pueden usar cookies de analítica.', '<p>Estas cookies pueden ayudar a distinguir visitas y sesiones. Podés administrarlas desde la configuración de tu navegador.</p>'),
 'terminos': ('Términos de uso', 'Las calculadoras brindan resultados matemáticos orientativos. La documentación oficial se obtiene ante ANSES o ARCA.', '<p>Usá las herramientas con datos propios o que estés autorizado a manejar. Un dígito verificador correcto no confirma asignación, titularidad ni situación fiscal.</p>'),
 'politica-editorial': ('Política editorial', 'Las guías se redactan a partir de fuentes oficiales y enlazan a la ficha original de cada trámite.', '<p>CualEsMiCuil mantiene el contenido y explica el alcance de las verificaciones matemáticas. Las guías indican la fecha de revisión de sus fuentes. Para iniciar un trámite, verificá los requisitos vigentes en el sitio del organismo.</p>'),
}
brand = '<a class="brand" href="/"><img src="/assets/logo.svg" width="41" height="41" alt=""> <span>CualEsMi<b>Cuil</b></span></a>'
faq = [
 ('¿Puedo saber mi CUIL exacto con el DNI?', 'Podés calcular combinaciones que cumplen el algoritmo. La constancia de ANSES indica cuál fue asignada a tu DNI.'),
 ('¿Por qué aparecen varios candidatos?', 'El mismo DNI puede producir un dígito verificador válido con distintos prefijos. Si tu CUIL fue asignado desde 2021, podés consultar las variantes válidas y confirmar el número en la constancia oficial de ANSES.'),
 ('¿Para qué se pide el género del DNI?', 'La calculadora lo usa para estimar el CUIL con la regla histórica. Desde 2021, los prefijos nuevos se asignan de forma aleatoria y sin codificar el género. Con la opción X se muestran todas las variantes válidas.'),
 ('¿Se guarda mi DNI?', 'La calculadora procesa el número en tu navegador. Sus campos no se guardan ni se envían a un servidor.'),
]
routes = []
aliases = {'calculadora-cuil':'cuil-por-dni','calculadora-cuit':'cuit-por-dni'}

clarity_hosts = "https://*.clarity.ms https://c.bing.com"
gtm_host = "https://www.googletagmanager.com"
ga_hosts = f"{gtm_host} https://*.google-analytics.com"
container_id = 'GTM-MM8TP63F'
content_security_policy = (
    f"default-src 'none'; script-src 'self' {gtm_host} https://*.clarity.ms; style-src 'self'; "
    f"img-src 'self' {clarity_hosts} {ga_hosts}; font-src 'self'; connect-src {clarity_hosts} {ga_hosts} https://*.google.com; "
    f"frame-src {gtm_host}; base-uri 'none'; form-action 'none'"
)
analytics_script = f'<script defer src="/assets/analytics.js" data-gtm="{container_id}"></script>'
gtm_fallback = f'<noscript><iframe src="{gtm_host}/ns.html?id={container_id}" title="Google Tag Manager" height="0" width="0" hidden></iframe></noscript>'

def url(slug): return '/' + slug + '/' if slug else '/'
def page(slug, title, desc, body, mode=None, index=True, extra=False, canonical_slug=None):
    path = url(slug)
    canonical = origin + (url(canonical_slug) if canonical_slug else path)
    if index: routes.append(canonical)
    graph = [{'@type':'WebSite','@id':origin+'/#website','name':'CualEsMiCuil','url':origin,'inLanguage':'es-AR','publisher':{'@id':origin+'/#publisher'}},
             {'@type':'Organization','@id':origin+'/#publisher','name':'CualEsMiCuil','url':origin,'logo':origin+'/assets/logo.svg'}]
    if slug and index:
        graph.append({'@type':'BreadcrumbList','itemListElement':[{'@type':'ListItem','position':1,'name':'Inicio','item':origin+'/'},{'@type':'ListItem','position':2,'name':title,'item':canonical}]})
    if mode or extra:
        graph.append({'@type':'WebApplication','name':title,'url':canonical,'description':desc,'applicationCategory':'UtilitiesApplication','operatingSystem':'Cualquier sistema con navegador','inLanguage':'es-AR','offers':{'@type':'Offer','price':0,'priceCurrency':'ARS'}})
    if slug in guides:
        graph.append({'@type':'Article','headline':title,'description':desc,'mainEntityOfPage':canonical,'inLanguage':'es-AR','dateModified':'2026-12-01','author':{'@id':origin+'/#publisher'},'citation':guides[slug][3]})
    if not slug:
        graph.append({'@type':'FAQPage','mainEntity':[{'@type':'Question','name':q,'acceptedAnswer':{'@type':'Answer','text':a}} for q,a in faq]})
    robots = 'index,follow,max-image-preview:large' if index else 'noindex,follow'
    script = '<script type="module" src="/assets/app.mjs"></script>' if mode else ''
    if extra:
        script = '<script type="module" src="/assets/extra.mjs"></script>'
    for old, new in aliases.items():
        body = body.replace(f'href="/{old}/"', f'href="/{new}/"')
    crumb = f'<nav class="wrap crumb" aria-label="Ruta de navegación"><a href="/">Inicio</a> / <span aria-current="page">{title}</span></nav>' if slug else ''
    final = f'''<!doctype html><html lang="es-AR"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><meta name="color-scheme" content="light"><meta name="theme-color" content="#1E40AF"><meta name="referrer" content="no-referrer"><meta http-equiv="Content-Security-Policy" content="{content_security_policy}">
{analytics_script}
<title>{escape(title)} | CualEsMiCuil</title><meta name="description" content="{escape(desc)}"><meta name="robots" content="{robots}"><link rel="canonical" href="{canonical}"><meta property="og:type" content="website"><meta property="og:site_name" content="CualEsMiCuil"><meta property="og:locale" content="es_AR"><meta property="og:title" content="{escape(title)}"><meta property="og:description" content="{escape(desc)}"><meta property="og:url" content="{canonical}"><meta property="og:image" content="{origin}/assets/social.png"><meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="/assets/logo.svg" type="image/svg+xml"><link rel="stylesheet" href="/assets/style.css"><script type="application/ld+json">{json.dumps({'@context':'https://schema.org','@graph':graph},ensure_ascii=False)}</script>{script}</head>
<body>{gtm_fallback}<a class="skip" href="#contenido">Saltar al contenido</a><header><div class="wrap bar">{brand}<nav class="nav" aria-label="Principal"><a href="/herramientas/">Herramientas</a><a href="/tramites/">Trámites</a>{anses_cta}<a href="/sobre-nosotros/">Sobre el sitio</a></nav></div></header>
<main id="contenido">{crumb}{body}</main><footer><div class="wrap">{brand}<p>Tus trámites, más simples.</p><p>Portal independiente. Las constancias oficiales se solicitan en ANSES o ARCA.</p><nav class="footlinks" aria-label="Información del sitio"><a href="/sobre-nosotros/">Sobre el sitio</a><a href="/contacto/">Contacto</a><a href="/privacidad/">Privacidad</a><a href="/cookies/">Cookies</a><a href="/terminos/">Términos</a><a href="/politica-editorial/">Política editorial</a></nav></div></footer></body></html>'''
    dest = dist / slug / 'index.html' if slug else dist / 'index.html'
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_text(final, encoding='utf-8')

home_icons = {
    'constancia-cuil': '<rect x="3" y="5" width="18" height="14" rx="2"/><circle cx="8" cy="10" r="1.5"/><path d="M5.5 15c.6-2 4.4-2 5 0M14 10h4m-4 4h4"/>',
    'certificacion-negativa': '<path d="M13 3H6a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V10zM13 3v7h7M8 15h8"/>',
    'codem': '<path d="M12 21 4 13a5 5 0 0 1 7-7l1 1 1-1a5 5 0 0 1 7 7zM7 12h3l1.5-2.5 2 5 1.5-2.5h2"/>',
    'calculadora-cuit': '<rect x="5" y="3" width="14" height="18" rx="2"/><path d="M8 7h8M8 12h1m6 0h1m-8 4h1m6 0h1"/>',
    'validar-cuil': '<path d="m12 3 7 3v5c0 4.5-2.8 7.8-7 10-4.2-2.2-7-5.5-7-10V6zM9 12l2 2 4-4"/>',
    'validar-cuit': '<rect x="4" y="5" width="16" height="7" rx="2"/><path d="M7 8.5h4m3 0h3M7 16l3 3 7-5"/>',
    'validar-cbu': '<path d="m3 8 9-5 9 5H3zm2 12h14M7 11v6m5-6v6m5-6v6"/>',
    'validar-cvu': '<rect x="6" y="3" width="12" height="18" rx="2"/><path d="m9 11 2 2 4-4m-4 8h2"/>',
    'calcular-aguinaldo': '<rect x="3" y="5" width="18" height="16" rx="2"/><path d="M7 3v4m10-4v4M3 10h18m-9 2v7m2-5h-3a1 1 0 0 0 0 2h2a1 1 0 0 1 0 2h-3"/>',
}

def tile(slug, title, desc, illustrated=False):
    if not illustrated:
        return f'<a class="tile" href="{url(slug)}"><strong>{title}</strong><span>{desc}</span></a>'
    return (
        f'<a class="tile tile-illustrated" href="{url(slug)}">'
        '<svg class="tile-icon" viewBox="0 0 24 24" width="44" height="44" aria-hidden="true" focusable="false" '
        f'fill="none" stroke="currentColor" stroke-width="1.65" stroke-linecap="round" stroke-linejoin="round">{home_icons[slug]}</svg>'
        f'<div class="tile-copy"><strong>{title}</strong><span>{desc}</span></div></a>'
    )

def section(title, desc, items):
    return f'<section class="wrap section"><h2>{title}</h2><p>{desc}</p><div class="grid">{items}</div></section>'

def head(title, desc):
    return f'<section class="page-head"><div class="wrap"><h1>{title}</h1><p>{desc}</p></div></section>'

def panel(mode):
    valid = mode.startswith('validar')
    cuit = mode.endswith('cuit')
    name = 'CUIT' if cuit else 'CUIL'
    official = '/constancia-cuit/' if cuit else '/constancia-cuil/'
    domain = 'arca.gob.ar' if cuit else 'argentina.gob.ar · ANSES'
    label = name if valid else 'DNI o base de CUIT' if cuit else 'Número de DNI'
    hint = 'Ingresá 11 dígitos. Podés usar guiones.' if valid else 'Ingresá un DNI de 7 u 8 dígitos o una base de CUIT de 10 dígitos.' if cuit else 'Ingresá 7 u 8 dígitos, con o sin puntos.'
    select = '' if valid else '<div><label for="prefix">Prefijo opcional</label><select id="prefix"><option value="">No lo sé</option><option>20</option><option>23</option><option>24</option><option>27</option></select></div>'
    if not valid and not cuit:
        select = '<div><label for="gender">Género según tu DNI</label><select id="gender" data-gender required aria-describedby="status"><option value="">Seleccioná una opción</option><option value="M">Masculino</option><option value="F">Femenino</option><option value="X">No binario (X)</option></select></div>'
    official_link = anses if not cuit else official
    result_cta = f'<p class="constancia-cta" data-result-constancia hidden>{anses_cta}<span> Sitio oficial de ANSES</span></p>' if mode == 'calculadora-cuil' else ''
    company_link = '<p class="note"><a href="/calculadora-cuit/">Calcular CUIT de empresa o sociedad</a></p>' if not valid and not cuit else ''
    return f'<form class="panel" data-tool="{mode}" data-clarity-mask="True" autocomplete="off" novalidate><h2>{"Validá" if valid else "Calculá"} {name} online</h2><p id="hint">{hint}</p><fieldset disabled><div class="fields {"single" if valid else ""}"><div><label for="identifier">{label}</label><input id="identifier" type="text" inputmode="numeric" autocomplete="off" spellcheck="false" maxlength="24" aria-describedby="hint status" placeholder="{"20-12345678-6" if valid else "12.345.678"}"></div>{select}</div><button class="primary" type="submit">{"Validar" if valid else "Calcular"} {name}</button></fieldset><noscript><p>Activá JavaScript para usar la herramienta en tu navegador.</p></noscript><div id="status" class="status" role="status" aria-live="polite"></div><div class="output"></div>{result_cta}<p class="note">Confirmá el número asignado con la <a href="{official_link}">constancia oficial</a> ({domain}).</p>{company_link}</form>'

def extra_form(slug, fields):
    inputs = []
    for key, label, attributes in fields:
        options = attributes.get('options')
        if options:
            choices = ''.join(f'<option value="{escape(value)}">{escape(text)}</option>' for value, text in options)
            control = f'<select id="{key}" name="{key}" required>{choices}</select>'
        else:
            attrs = ' '.join(f'{attr}="{escape(str(value))}"' for attr, value in attributes.items())
            control = f'<input id="{key}" name="{key}" {attrs} required>'
        inputs.append(f'<div><label for="{key}">{label}</label>{control}</div>')
    button = 'Validar' if slug.startswith('validar-') else 'Calcular'
    return (f'<form class="panel" data-extra="{slug}" data-clarity-mask="True" autocomplete="off"><fieldset disabled>'
            f'<div class="fields">{"".join(inputs)}</div><button class="primary" type="submit">{button}</button>'
            '</fieldset><noscript><p>Activá JavaScript para usar esta herramienta.</p></noscript><div class="status" role="status" aria-live="polite"></div></form>')

extra_tiles = ''.join(tile(slug, *data[:2]) for slug, data in CALCULATORS.items())
tool_tiles = ''.join(tile(s,*data) for s,data in tools.items())
home_desc = 'Estimá tu CUIL y encontrá guías de ANSES, ARCA y otros trámites argentinos. Herramientas gratuitas, sin registro.'
hero = f'<section class="hero"><div class="wrap hero-grid"><div class="intro"><span class="slogan">Tus trámites, más simples.</span><h1>¿Cuál es mi <em>CUIL?</em></h1><p>Estimá tu CUIL y encontrá herramientas gratuitas para tus trámites en Argentina.</p><div class="trust"><span>Cálculo en tu navegador</span><span>Sin guardar tu DNI</span></div></div>{panel("calculadora-cuil")}</div></section>'
steps = ''.join(f'<div class="step"><strong>{t}</strong><p>{d}</p></div>' for t,d in [('Ingresá tu DNI','Usá 7 u 8 dígitos y elegí el género según tu DNI.'),('Revisá los candidatos','Módulo 11 calcula el dígito verificador. Si tu CUIL fue asignado desde 2021, podés revisar los candidatos para los prefijos 20, 23, 24 y 27.'),('Confirmá el CUIL asignado','Consultá tu <a href="/constancia-cuil/">constancia de ANSES</a> para confirmar el número.')])
context = f'''<section class="wrap section"><div class="faq"><h2>Cómo se calcula el CUIL o CUIT</h2><p>Los dos primeros dígitos forman el prefijo. En el CUIL calculado a partir del DNI, los ocho siguientes corresponden al documento. El último es el dígito verificador: se calcula con Módulo 11 sobre los primeros diez. Para una sociedad se usa una base de CUIT conocida.</p><h2>¿El CUIL y el CUIT son lo mismo?</h2><p>En personas humanas pueden coincidir. ANSES usa el CUIL para trámites laborales y previsionales. ARCA usa la CUIT para identificación tributaria. Consultá la <a href="/diferencia-cuil-cuit-cdi/">diferencia entre CUIL, CUIT y CDI</a>.</p><h2>Descargá gratis tu constancia de CUIL</h2><p>La constancia de ANSES acredita el número que te asignaron. Completá tus datos en el formulario oficial y descargá o imprimí el comprobante. Consultá la <a href="/constancia-cuil/">guía para obtener la constancia</a>.</p></div></section>'''
faq_body = ''.join(f'<details><summary>{q}</summary><p>{a}</p></details>' for q,a in faq)
featured = [
    ('constancia-cuil','Constancia de CUIL','Descargá el comprobante oficial de ANSES.'),
    ('certificacion-negativa','Certificación Negativa','Qué acredita y cómo solicitarla en ANSES.'),
    ('codem','Mi obra social (CODEM)','Consultá qué obra social figura y obtené tu comprobante.'),
]
page('', '¿Cuál es mi CUIL? Trámites y herramientas de Argentina', home_desc, hero+
     section('Trámites destacados','Guías breves para saber qué necesitás y cómo iniciar cada trámite.',''.join(tile(*item, illustrated=True) for item in featured))+
     section('Herramientas gratuitas','Calculadoras y validadores que funcionan en tu navegador.',
         ''.join(tile(slug,*tools[slug], illustrated=True) for slug in ['calculadora-cuit','validar-cuil','validar-cuit'])+
         ''.join(tile(slug,*CALCULATORS[slug][:2], illustrated=True) for slug in ['validar-cbu','validar-cvu','calcular-aguinaldo']))+
     '<p class="wrap"><a href="/herramientas/">Ver todas las herramientas</a> · <a href="/tramites/">Ver todos los trámites</a></p>'+
     context+
     section('Cómo funciona el cálculo','El CUIL suele mostrarse con dos dígitos de prefijo, ocho de base y uno de control.',steps)+
     f'<section class="wrap section"><div class="faq"><h2>Preguntas frecuentes</h2>{faq_body}<p class="source">Fuentes: <a href="{anses}">ANSES en Argentina.gob.ar</a> y <a href="{norma}">Resolución 286/2021</a>.</p></div></section>', 'calculadora-cuil')
method = '<h2>Cómo se obtiene el dígito verificador</h2><p>Se multiplican los diez dígitos de la base por 5, 4, 3, 2, 7, 6, 5, 4, 3 y 2. Se suman los productos y se calcula el resto módulo 11. Si el resto es 0, el dígito es 0. Si es 1, esa base no admite un dígito válido. Para los demás restos, el dígito es 11 menos el resto.</p><p>Ejemplo de cálculo: la base 20-12345678 suma 148. El resto es 5 y el dígito verificador es 6.</p>'
for slug,(title,desc) in tools.items():
    extra = {
        'calculadora-cuil':'<h2>Cómo calcular un CUIL a partir del DNI</h2><ol><li>Ingresá los 7 u 8 dígitos del DNI. Para un DNI de 7 dígitos, la herramienta agrega un cero a la izquierda.</li><li>Elegí la opción que corresponda en el formulario y pulsá Calcular CUIL.</li><li>Compará el resultado estimado con tu <a href="/constancia-cuil/">constancia oficial de CUIL</a> para confirmar qué número te asignó ANSES.</li></ol><h2>Cómo se elige el prefijo histórico</h2><p>Masculino prioriza el 20 y femenino el 27. Si la base inicial da resto 1, el cálculo histórico usa el prefijo 23 y vuelve a calcular el dígito. La opción no binario (X) muestra las combinaciones válidas entre 20, 23, 24 y 27.</p><h2>Qué cambió en 2021</h2><p>Para los nuevos CUIL, el prefijo se asigna de forma aleatoria. El mismo DNI puede producir varios candidatos con un dígito verificador correcto. La <a href="https://www.argentina.gob.ar/normativa/nacional/norma-350568">Resolución 286/2021</a> explica el cambio en la asignación. Leé la <a href="/prefijos-cuil/">guía de prefijos y normativa</a>.</p>',
        'calculadora-cuit':'<h2>Personas humanas y sociedades</h2><p>El DNI genera candidatos personales. Para una sociedad, ingresá la base de diez dígitos que ya conocés, sin el último dígito. Consultá su inscripción en <a href="/constancia-cuit/">ARCA</a>.</p>',
        'validar-cuil':'<h2>Qué indica el resultado</h2><p>El validador revisa si el último de los 11 dígitos coincide con el cálculo módulo 11 y si reconoce el prefijo. Un resultado correcto comprueba la consistencia del número ingresado. La asignación y la titularidad se confirman con ANSES. Si el número falla, revisá que esté completo y cotejalo con tu comprobante. Consultá la <a href="/constancia-cuil/">constancia oficial</a> para confirmar el registro.</p>',
        'validar-cuit':'<h2>Qué indica el resultado</h2><p>La herramienta contempla los prefijos personales 20, 23, 24 y 27 y los societarios 30, 33 y 34. Para conocer la inscripción, consultá la <a href="/constancia-cuit/">constancia de ARCA</a>.</p>',
    }[slug]
    body = head(title,desc)+f'<div class="wrap"><article class="article">{panel(slug)}{extra}{method}<p><a href="/herramientas/">Ver todas las herramientas</a></p></article></div>'
    public_slug = aliases.get(slug,slug)
    page(public_slug,title,desc,body,slug)
    if public_slug != slug:
        page(slug,title,desc,body,slug,index=False,canonical_slug=public_slug)
for slug, (title, desc, fields, method, source) in CALCULATORS.items():
    reference = f'<p class="source"><a href="{source}" target="_blank" rel="noopener noreferrer">Consultar fuente oficial</a></p>' if source else ''
    body = (head(title,desc) + f'<div class="wrap"><article class="article">{extra_form(slug,fields)}'
            f'<h2>Cómo se interpreta el resultado</h2><p>{method}</p>{reference}'
            '<p>Revisado el <time datetime="2026-12-01">1 de diciembre de 2026</time>.</p>'
            '<p><a href="/herramientas/">Ver todas las herramientas</a></p></article></div>')
    page(slug,title,desc,body,extra=True)
for slug,(title,desc,body,source,label) in guides.items():
    page(slug,title,desc,head(title,desc)+f'<div class="wrap"><article class="article">{body}<div class="source"><h2>Fuente oficial</h2><p><a href="{source}" target="_blank" rel="noopener noreferrer">{label}</a> · {urlsplit(source).netloc}</p><p>Revisado el <time datetime="2026-12-01">1 de diciembre de 2026</time> por CualEsMiCuil.</p></div><p><a href="/tramites/">Ver todas las guías</a></p></article></div>')
for slug,(title,desc,body) in info.items():
    page(slug,title,desc,head(title,desc)+f'<div class="wrap"><article class="article">{body}</article></div>',index=slug not in {'contacto','cookies','terminos'})
page('herramientas','Herramientas gratuitas para Argentina','Calculá o validá CUIL, CUIT, CBU y CVU. Estimá el aguinaldo, las vacaciones y otros importes desde tu navegador.',head('Herramientas gratuitas para Argentina','Calculá o validá CUIL, CUIT, CBU y CVU. Estimá el aguinaldo, las vacaciones y otros importes desde tu navegador.')+section('Identificación','Calculá o comprobá identificadores argentinos.',tool_tiles)+section('Cuentas, trabajo e impuestos','Validá el formato de una cuenta o calculá un importe orientativo.',extra_tiles))
page('tramites','Guías de trámites argentinos','Guías de ANSES, ARCA, RENAPER y otros organismos para resolver trámites argentinos.',head('Guías de trámites argentinos','Guías de ANSES, ARCA, RENAPER y otros organismos para resolver trámites argentinos.')+section('Identificación y constancias','Consultá los requisitos y pasos de cada trámite.', ''.join(tile(s,*data[:2]) for s,data in guides.items() if s not in GUIDES))+section('Otros trámites ciudadanos','Buscá aportes, documentación, infracciones, códigos postales y padrón.', ''.join(tile(s,*guides[s][:2]) for s in GUIDES)))
page('404','Página no encontrada','Volvé al inicio para encontrar tu herramienta o guía.',head('Página no encontrada','Volvé al inicio para encontrar tu herramienta o guía.')+'<div class="wrap section"><a href="/">Volver al inicio</a></div>',index=False)
(dist/'404/index.html').replace(dist/'404.html')
(dist/'404').rmdir()
(dist/'robots.txt').write_text(f'User-agent: *\nAllow: /\nSitemap: {origin}/sitemap.xml\n')
(dist/'sitemap.xml').write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+''.join(f'<url><loc>{r}</loc></url>\n' for r in routes)+'</urlset>\n')
