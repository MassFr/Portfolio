#!/usr/bin/env python3
"""Génère toutes les pages statiques. Usage : SITE_URL=https://exemple.fr python3 tools/build.py"""
import os, json, html, pathlib
from urllib.parse import urlparse
ROOT = pathlib.Path(__file__).resolve().parent.parent
SITE = os.environ.get("SITE_URL") or "https://massfr.github.io/Portfolio".rstrip("/")
IMG = "https://framerusercontent.com/images/"
e = html.escape
NAME = "Massimo Feltrin"
GA_ID = os.environ.get("GA_ID", "G-MGGE26ZT9S")  # Google Analytics 4 (même propriété que l'ancien site)
EMAIL = os.environ.get("CONTACT_EMAIL") or "contact@exemple.fr"  # défini au moment du build : CONTACT_EMAIL=... python3 tools/build.py
OG_ID = "GvTGEuUInlKXX3cSd2HizRVD1w.png"  # image de partage du site Framer (1200×630)

def _local(i):
    return (ROOT / "assets" / "img" / i).exists()

def img(i):
    """Chemin relatif vers l'image locale si elle a été téléchargée (tools/fetch_images.py), sinon l'URL d'origine."""
    if i.startswith("http") or i.startswith("/"):
        return i
    return "{P}assets/img/" + i if _local(i) else IMG + i

def absimg(i):
    return f"{SITE}/assets/img/{i}" if _local(i) else IMG + i

SUN = '<svg class="sun" viewBox="0 0 24 24" fill="none" aria-hidden="true"><circle cx="12" cy="12" r="4.5" fill="#FF4D4D"/>' + "".join(f'<line x1="12" y1="1.8" x2="12" y2="4.2" stroke="#FF4D4D" stroke-width="2" stroke-linecap="round" transform="rotate({i*45} 12 12)"/>' for i in range(8)) + '</svg>'
MOON = '<svg class="moon" viewBox="0 0 24 24" fill="none" aria-hidden="true"><path d="M20.5 14.6A8.5 8.5 0 0 1 9.4 3.5a8.5 8.5 0 1 0 11.1 11.1Z" fill="#F1F1EC"/></svg>'

FONTS = "https://fonts.googleapis.com/css2?family=Geist:wght@400;500;600&family=Geist+Mono&family=Instrument+Serif&display=swap"

def head(title, desc, path, og=None, og_alt="Portfolio de Massimo Feltrin", jsonld=None, robots="index,follow", typ="website", canonical=True):
    url = f"{SITE}{path}"
    if not og or og.lower().endswith(".svg"):
        og = absimg(OG_ID)  # les réseaux sociaux n'affichent pas les SVG
    fav_dark = ""
    ga = f'<script async src="https://www.googletagmanager.com/gtag/js?id={GA_ID}"></script>\n<script>window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments)}}gtag("js",new Date());gtag("config","{GA_ID}");</script>' if GA_ID else ""
    ld = f'<script type="application/ld+json">{json.dumps(jsonld, ensure_ascii=False)}</script>' if jsonld else ""
    return f'''<!doctype html>
<html lang="fr" data-theme="light">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<meta name="robots" content="{robots}, max-image-preview:large">
<meta name="author" content="{NAME}">
<meta name="theme-color" content="#ffffff" media="(prefers-color-scheme: light)">
<meta name="theme-color" content="#181816" media="(prefers-color-scheme: dark)">
{f'<link rel="canonical" href="{url}">' if canonical else ""}
<link rel="icon" href="{{P}}assets/img/favicon-32.png?v=2" type="image/png" sizes="32x32">
<link rel="icon" href="{{P}}assets/img/icon-192.png?v=2" type="image/png" sizes="192x192">
<link rel="apple-touch-icon" href="{{P}}assets/img/apple-touch-icon.png?v=2">
<link rel="manifest" href="{{P}}site.webmanifest">
{fav_dark}
<meta property="og:type" content="{typ}">
<meta property="og:site_name" content="{NAME}, portfolio">
<meta property="og:locale" content="fr_FR">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
{f'<meta property="og:url" content="{url}">' if canonical else ""}
<meta property="og:image" content="{e(og)}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="{e(og_alt)}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{e(title)}">
<meta name="twitter:description" content="{e(desc)}">
<meta name="twitter:image" content="{e(og)}">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="preload" as="style" href="{FONTS}">
<link rel="stylesheet" href="{FONTS}" media="print" onload="this.media='all'">
<noscript><link rel="stylesheet" href="{FONTS}"></noscript>
<link rel="stylesheet" href="{{P}}assets/css/style.css">
<script>try{{var t=localStorage.getItem("bentofolio-theme");if(t!=="dark"&&t!=="light")t=matchMedia("(prefers-color-scheme: dark)").matches?"dark":"light";document.documentElement.dataset.theme=t}}catch(e){{}}</script>
{ld}
{ga}
</head>
<body>
<a class="skip" href="#contenu">Aller au contenu</a>
'''

def nav(cur=""):
    links = [("Projets", "{P}projets/", "projets"), ("Parcours", "{H}#parcours", ""), ("Diplômes", "{H}#diplomes", ""), ("Certifications", "{H}#certifications", "")]
    a = "".join(f'<a href="{h}"{" aria-current=\"page\"" if c and c==cur else ""}>{t}</a>' for t, h, c in links)
    m = "".join(f'<a href="{h}">{t}</a>' for t, h, c in links) + '<a class="cta" href="{H}#contact">Me contacter</a>'
    return f'''<header class="nav-wrap"><nav class="nav" aria-label="Navigation principale">
<a class="brand" href="{{H}}">Massimo Feltrin<i aria-hidden="true"></i></a>
<div class="nav-right">
<div class="nav-links">{a}</div>
<button class="toggle" type="button" role="switch" aria-checked="false" aria-label="Passer en mode sombre" data-theme-toggle><span class="star" style="left:14px;top:10px;width:2px;height:2px"></span><span class="star" style="left:22px;top:22px;width:1.5px;height:1.5px"></span><span class="star" style="left:10px;top:26px;width:1px;height:1px"></span><span class="knob">{SUN}{MOON}</span></button>
<a class="cta-nav" href="{{H}}#contact">Me contacter</a>
<button class="burger" type="button" aria-label="Ouvrir le menu" aria-expanded="false" aria-controls="menu"><span></span><span></span><span></span></button>
</div>
<div class="menu" id="menu">{m}</div>
</nav></header>
'''

FOOT = '''<footer class="foot muted-s"><span>© 2026 Massimo Feltrin</span><a href="#top" class="btn-txt">Haut de page ↑</a></footer>
<script src="{P}assets/js/main.js" defer></script>
</body>
</html>
'''

def finish(s, depth):
    P = "../" * depth
    H = P or "./"
    return s.replace("{P}", P).replace("{H}", H).replace("{EMAIL}", EMAIL)

# version des fichiers CSS/JS dans l'URL : le navigateur recharge la feuille de style dès qu'elle change
import hashlib
def _v(rel):
    return hashlib.md5((ROOT / rel).read_bytes()).hexdigest()[:8]
def bust(s):
    return s.replace("assets/css/style.css\"", f"assets/css/style.css?v={_v('assets/css/style.css')}\"").replace("assets/js/main.js\"", f"assets/js/main.js?v={_v('assets/js/main.js')}\"")

def write(path, content):
    f = ROOT / path.strip("/") / "index.html" if path != "/" else ROOT / "index.html"
    f.parent.mkdir(parents=True, exist_ok=True)
    f.write_text(bust(content), encoding="utf-8")

def marquee(items, rev=False, dur=40):
    g = lambda hidden: f'<div class="marq-group"{" aria-hidden=\"true\"" if hidden else ""}>' + "".join(f'<span class="chip">{e(i)}</span>' for i in items) + "</div>"
    return f'<div class="marq{" rev" if rev else ""}" style="--dur:{dur}s"><div class="marq-track">{g(False)}{g(True)}</div></div>'

def title_words(parts):
    return "".join(f"<em>{e(t)}</em>" if a else f"<span>{e(t)}</span>" for t, a in parts)

PROJECTS_HOME = [
 ("bureau-3d", "bureau-3d.jpg", "Le bureau de Massimo en 3D : une pièce meublée posée sur une île flottante, avec une cascade et des nuages", "Le bureau en 3D", "Portfolio interactif en 3D · personnel"),
 ("appli-revision", "appli-revision.jpg", "Écran d’accueil de l’application Mes révisions : progression du DAEU B et cinq matières", "Mes révisions", "Appli de révision DAEU B · personnel"),
 ("punchline", "punchline.jpg", "Accueil du site Punchline : titre en grand sur fond bleu et pochettes d’albums", "Punchline", "Blindtests et mini-jeux musicaux · personnel"),
]
DIPLOMES = [("2019-2020","Master 2 Stratégie d’innovation et communication","ENC Nantes","Titre de manager de projets innovants"),("2018-2019","Master 1 Management de projets de communication","ENC Nantes","Titre de chargé de développement commercial et marketing"),("2017-2018","Bachelor Marketing digital et réseaux sociaux","ISEFAC Nantes","Titre de chargé de communication 360°"),("2015-2017","DUT Métiers du multimédia et de l’internet","IUT Angoulême","")]
JOBS = [("2025-2026","Site e-commerce et stratégie digitale","Solymea","E-commerce"),("2025","Chargé de marketing","ThinkDeep AI","IA"),("2022-2023","Chargé de communication","TotalEnergies","Industrie"),("2021-2022","Responsable digital e-commerce","Intermarché","Retail"),("2019-2020","Chargé de communication","Gérontopôle / Iprade","Recherche"),("2018-2019","Site web, SEO et catalogue produit","Hospimedi / Coveto","Web")]
# Badges Claude Academy (Anthropic), du plus récent au plus ancien (6 puis 5 déc. 2026) : nom affiché, identifiant de vérification (academy.claude.com/verify/<id>)
CLAUDE_BADGES = [("Introduction to Claude Cowork","208c9ab7b84dc17aaedc713ea60fecde"),("AI Fluency for small businesses","d4257cc9bd95f3df49e134eb459cb001"),("AI capabilities and limitations","00f2c8d361b3a9bd1216a3f12b821a0e"),("Claude 101","201dd6e1beb51305533ba832ee323348"),("AI Fluency: Framework and foundations","4a649c0d72f2cb167c05de74ccd9e6ee"),("AI Fluency for creative work","a3934d4150507c99aabc4a844db96741")]
CERTS = [("Badges Claude Academy","Décembre 2026 · Anthropic · cliquez sur un badge pour le vérifier"),("CS50’s Computer Science for Business","Novembre 2026 · Harvard University"),("NVIDIA Technologies Curriculum 2025","Octobre 2025 · technologies NVIDIA et applications au marketing et à l’IA."),("NVIDIA Marketing Guidelines 2025","Octobre 2025 · standards et bonnes pratiques marketing."),("Marketing Expert certifié (Google)","Mai 2024 · mesure et performance des campagnes ; cours Google Analytics avancé, fév. 2024."),("Langues","Français natif · Anglais C1 · Espagnol A2")]

def proj_card(slug, cover, alt, title, sub, depth_prefix="{P}"):
    return f'''<a class="proj reveal" href="{depth_prefix}work/{slug}/"><img class="cover" src="{img(cover)}" alt="{e(alt)}" width="1000" height="704" loading="lazy" decoding="async"><div class="meta"><div><h3>{e(title)}</h3><p class="muted-l">{e(sub)}</p></div><span class="arrow" aria-hidden="true"><i></i></span></div></a>'''

CONTACT = '''<section class="contact" id="contact" aria-labelledby="t-contact"><div><span class="mono">Contact</span><h2 class="contact-title" id="t-contact">Parlons de votre <em>prochain projet ?</em></h2></div>
<div class="right"><p class="ondark">Un poste, une mission, un sujet compliqué à expliquer : écrivez-moi, je réponds vite.</p><div class="pillmail"><span>{EMAIL}</span><a href="mailto:{EMAIL}">M’écrire</a></div><div class="lis"><a class="li" href="https://www.linkedin.com/in/massimo-feltrin" target="_blank" rel="noopener me">Me retrouver sur LinkedIn <span class="sq" aria-hidden="true"><i></i></span></a><a class="li gh" href="https://github.com/MassFr" target="_blank" rel="noopener me">Voir mon GitHub <span class="sq" aria-hidden="true"><i></i></span></a></div></div></section>'''

CV_EN_FILE = "assets/cv/CV-Massimo-Feltrin-EN.pdf"

def cv_en():
    """Bouton CV (EN) : affiché seulement si le PDF est présent dans assets/cv/."""
    if not (ROOT / CV_EN_FILE).exists():
        return ""
    return '<a href="{P}' + CV_EN_FILE + '" download="CV-Massimo-Feltrin-EN.pdf" type="application/pdf">CV (EN) <span class="sq" aria-hidden="true"><i></i></span></a>'

def home():
    title = "Massimo Feltrin, chargé de communication et marketing"
    desc = "Portfolio de Massimo Feltrin, chargé de communication et marketing digital à Pau : sites web, vidéo, identité visuelle et projets persos (Solymea, Punchline)."
    ld = {"@context":"https://schema.org","@graph":[
      {"@type":"WebSite","@id":SITE+"/#website","url":SITE+"/","name":"Massimo Feltrin, portfolio","inLanguage":"fr-FR"},
      {"@type":"Person","@id":SITE+"/#person","name":NAME,"url":SITE+"/","jobTitle":"Chargé de communication et marketing","image":absimg("sUqF4yxP3qoC7gc05fTXUhx6Q.jpg"),"address":{"@type":"PostalAddress","addressLocality":"Pau","addressCountry":"FR"},"sameAs":["https://www.linkedin.com/in/massimo-feltrin","https://github.com/MassFr"],"alumniOf":[{"@type":"CollegeOrUniversity","name":"ENC Nantes"},{"@type":"CollegeOrUniversity","name":"IUT Angoulême"}],"knowsAbout":["Communication digitale","Marketing digital","SEO","Google Analytics","Communication interne"]}]}
    s = head(title, desc, "/", jsonld=ld)
    s += '<div id="top"></div>' + nav("")
    cards = "".join(proj_card(*p) for p in PROJECTS_HOME)
    cards += '''<a class="proj reveal" href="{P}projets/"><svg class="cover" viewBox="0 0 400 352" role="img" aria-label="Illustration : grille de projets" style="background:linear-gradient(135deg,#FF6B6B,#FF4D4D)"><g fill="#fff">'''
    for r in range(3):
        for c in range(4):
            cards += f'<rect x="{66+c*66}" y="{70+r*66}" width="52" height="52" rx="10" opacity="{0.35 if (r+c)%2==0 else 0.9}"/>'
    cards += '''</g></svg><div class="meta"><div><h3>Voir tous mes projets</h3></div><span class="arrow" aria-hidden="true"><i></i></span></div></a>'''
    dips = "".join(f'<div class="card dip"><span class="mono">{w}</span><h3 class="dip-t">{e(t)}</h3><span class="muted-s">{e(o)}</span>' + (f'<span class="muted-s dip-n">{e(n)}</span>' if n else "") + '</div>' for w, t, o, n in DIPLOMES)
    jobs = "".join(f'<div class="job"><span class="mono when">{w}</span><div class="what"><span class="ttl">{e(t)}</span><span class="muted-s">{e(o)}</span></div><span class="mono tag">{e(g)}</span></div>' for w,t,o,g in JOBS)
    badges = "".join(f'<a href="https://academy.claude.com/verify/{i}" target="_blank" rel="noopener">{e(n)} <span class="sq" aria-hidden="true"><i></i></span></a>' for n, i in CLAUDE_BADGES)
    certs = "".join(f'<div class="cert reveal"><div><span class="ttl">{e(t)}</span><span class="muted-s">{e(d)}</span></div><span class="btn-txt" aria-hidden="true">→</span></div>' if t != "Badges Claude Academy" else f'<div class="cert cert-badges reveal"><div><span class="ttl">{e(t)}</span><span class="muted-s">{e(d)}</span><div class="badges">{badges}</div></div></div>' for t,d in CERTS)
    s += f'''<main id="contenu">
<section class="hero" aria-label="Présentation">
<div class="row stack-m">
<div class="card intro">
<div class="intro-top"><img class="portrait" src="{img('sUqF4yxP3qoC7gc05fTXUhx6Q.jpg')}" alt="Portrait de Massimo Feltrin" width="240" height="240" fetchpriority="high" decoding="async"><span class="status"><i aria-hidden="true"></i>Ouvert aux opportunités</span></div>
<h1 class="hero-title">Massimo Feltrin.<span class="sr-only"> Chargé de communication et marketing digital à Pau</span></h1>
<div class="bar" aria-hidden="true"></div>
<p class="lead">Je fais de la communication et du marketing digital. Plutôt éclectique, je trouve vite mes marques quel que soit le sujet. Passionné de foot et de jeux vidéo, je suis aussi de près la tech et l’IA.</p>
<div class="btns"><a class="btn primary" href="{{P}}projets/">Voir mes projets</a><a class="btn ghost" href="#parcours">Mon parcours ↓</a></div>
</div>
<div class="side">
<div class="card clock-card"><div class="top"><span class="mono">Basé à</span><span class="mono">UTC+1</span></div>
<div class="clock" data-clock data-tz="Europe/Paris" role="img" aria-label="Heure locale">
<svg viewBox="0 0 64 64" aria-hidden="true"><circle cx="32" cy="32" r="31" fill="var(--dial)" stroke="var(--dial-line)"/>{"".join(f'<line x1="32" y1="5" x2="32" y2="{10 if i%3==0 else 8}" stroke="var(--ink)" stroke-opacity="{0.7 if i%3==0 else 0.3}" stroke-width="1.5" stroke-linecap="round" transform="rotate({i*30} 32 32)"/>' for i in range(12))}
<line class="h" x1="32" y1="32" x2="32" y2="18" stroke="var(--ink)" stroke-width="3" stroke-linecap="round"/><line class="m" x1="32" y1="32" x2="32" y2="11" stroke="var(--ink)" stroke-width="2" stroke-linecap="round"/><line class="s" x1="32" y1="32" x2="32" y2="9" stroke="#FF4D4D" stroke-width="1.2" stroke-linecap="round"/><circle cx="32" cy="32" r="2.5" fill="#FF4D4D"/></svg>
<div><b>09:30</b><small>Pau, France · mobile en Nouvelle-Aquitaine</small></div></div></div>
<div class="stats"><div class="card stat"><span class="mono">Expérience</span><b>4 ans</b><span class="muted-l">Chargé de communication/marketing</span></div><div class="card stat"><span class="mono">Domaines</span><b><span class="hl">6</span></b><span class="muted-l">secteurs : e-commerce, IA, industrie, retail, recherche, web</span></div></div>
</div></div>
<div class="row stack-m">
<div class="card now"><span class="mono">Actuellement</span><p class="h3"><span>Création</span><span>d’un</span><span>site</span><span>pour</span><span>un</span><span>artisan</span></p>
<a class="btn ghost" style="align-self:flex-start" href="https://massfr.github.io/site-antoine-aubry/" target="_blank" rel="noopener">Voir le site d’Antoine <span class="sq" aria-hidden="true"><i></i></span></a>
<div style="display:flex;flex-direction:column;gap:12px"><div style="display:flex;justify-content:space-between" class="muted-s"><span>Projet en cours</span><span>60 %</span></div><div class="progress" role="progressbar" aria-valuenow="60" aria-valuemin="0" aria-valuemax="100" aria-label="Avancement du projet"><i style="width:60%"></i></div></div></div>
<div class="card findme"><span class="mono">Me trouver</span><div class="links"><a href="https://www.linkedin.com/in/massimo-feltrin" target="_blank" rel="noopener me">LinkedIn <span class="sq" aria-hidden="true"><i></i></span></a><a href="https://github.com/MassFr" target="_blank" rel="noopener me">GitHub <span class="sq" aria-hidden="true"><i></i></span></a><a href="mailto:{EMAIL}">E-mail <span class="sq" aria-hidden="true"><i></i></span></a><a href="{{P}}assets/cv/CV-Massimo-Feltrin.pdf" download="CV-Massimo-Feltrin.pdf" type="application/pdf">CV (FR) <span class="sq" aria-hidden="true"><i></i></span></a>{cv_en()}</div></div>
</div>
<div class="card tools"><h2 class="mono">Outils &amp; compétences</h2>{marquee(["Communication digitale","Marketing digital","SEO","Google Analytics","LinkedIn Campaigns","Mailchimp","UX/UI","Shopify"],False,36)}{marquee(["WordPress","Premiere Pro","Photoshop","Illustrator","Agents IA","n8n","Zapier","Claude"],True,30)}</div>
</section>
<section class="section" id="projets" aria-labelledby="t-projets"><div class="head"><h2 class="h2" id="t-projets">{title_words([("Projets",0),("récents",1)])}</h2><span class="mono">2021 – 2026</span></div><div class="grid2 recents">{cards}</div></section>
<section class="section" id="parcours" aria-labelledby="t-parcours"><div class="head"><h2 class="h2" id="t-parcours">{title_words([("Mon parcours",0),("pro",1)])}</h2><span class="mono">Expérience</span></div><div class="card jobs">{jobs}</div></section>
<section class="section" id="diplomes" aria-labelledby="t-dip"><div class="head"><h2 class="h2" id="t-dip">{title_words([("Mes",0),("diplômes",1)])}</h2><span class="mono">Formation</span></div><div class="dgrid">{dips}</div></section>
<section class="section" id="certifications" aria-labelledby="t-certs"><div class="head"><h2 class="h2" id="t-certs">{title_words([("Certifications &",0),("langues",1)]).replace("&amp;","&amp;")}</h2><span class="mono">À jour 2026</span></div><div class="card certs">{certs}</div></section>
{CONTACT}
</main>
'''
    s += FOOT
    write("/", finish(s, 0))


sys_path = str(ROOT / "tools"); import sys; sys.path.insert(0, sys_path)
from data_d import A, LIST, ORDER, SHORT

# <title> de 60 caractères au plus (au-delà, Google coupe), description de 160 au plus
SEO_TITLE = {
 "solymea": "Solymea, boutique Shopify de bijoux",
 "lunesse": "Délices de Lunesse : logo et charte",
 "jaufertie": "Parc de la Jaufertie : flyers et affiches",
 "gerontobservatoire": "GérontObservatoire : journal et newsletter",
 "iprade": "Iprade : identité visuelle et WordPress",
 "coupe-na": "Coupe Nouvelle-Aquitaine, affiche et post",
 "urban-revolution": "Urban Revolution, affiche de festival",
 "tan": "Appli TAN Nantes : maquettes UX/UI",
 "volcom": "Univers Volcom : exploration typographique",
 "fiches-revision": "Fiches de révision interactives DAEU B",
 "appli-revision": "Mes révisions, une appli pour le DAEU B",
 "punchline": "Punchline : blindtests et mini-jeux",
 "asm-stats": "Monaco Stats : les chiffres de l’AS Monaco",
 "atlas-totalenergies": "Atlas des projets TotalEnergies",
 "bureau-3d": "Le bureau de Massimo, un portfolio en 3D",
}
SEO_DESC = {
 "tan": "Projet personnel : maquettes mobile d’une application TAN (Nantes) plus claire, avec choix du départ et de l’arrivée et un trajet lisible, sous Adobe XD.",
 "asm-stats": "Projet personnel : Monaco Stats, un site de statistiques sur l’AS Monaco avec fiches joueurs, matchs, xG et comparateur, mis à jour chaque jour.",
 "atlas-totalenergies": "Projet personnel : un atlas non officiel de 58 projets TotalEnergies, expliqués à partir du Document d’enregistrement universel 2025.",
 "bureau-3d": "Projet personnel : un portfolio en 3D, un bureau sur une île flottante où chaque objet ouvre une partie de mon parcours. Blender et Three.js.",
 "appli-revision": "Projet personnel : une appli de révision pour le DAEU B, installable sur téléphone, avec 42 chapitres, des exercices corrigés et un planning.",
}

def cover_alt(slug):
    return A[slug]["cover"]

def ld_breadcrumb(items):
    return {"@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":i+1,"name":n,"item":SITE+u} for i,(n,u) in enumerate(items)]}

def project_page(slug):
    d = A[slug]
    path = f"/work/{slug}/"
    cov, cov_alt = d["cover"]
    title = SEO_TITLE.get(slug, d["title"]) + " | Massimo Feltrin"
    desc = SEO_DESC.get(slug, d["desc"])
    ld = {"@context":"https://schema.org","@graph":[
      {"@type":"CreativeWork","@id":SITE+path+"#work","name":d["title"],"description":desc,"url":SITE+path,"image":absimg(cov),"inLanguage":"fr-FR","author":{"@type":"Person","name":NAME,"url":SITE+"/"},"mainEntityOfPage":SITE+path},
      ld_breadcrumb([("Accueil","/"),("Projets","/projets/"),(d["title"].split(" : ")[0],path)])]}
    s = head(title, desc, path, og=absimg(cov), og_alt=cov_alt, jsonld=ld, typ="article")
    s += '<div id="top"></div>' + nav("projets")
    meta = "".join(f'<div><span class="mono">{e(k)}</span><span>{e(v)}</span></div>' for k, v in d["meta"])
    ctx_t, ctx_p = d["ctx"]
    steps_t, steps = d["steps"]
    st = "".join(f'<div class="step reveal"><span class="mono">Étape 0{i+1}</span><h3>{e(t)}</h3><p class="muted-l">{e(x)}</p></div>' for i, (t, x) in enumerate(steps))
    shots = d.get("shots") or []
    sh = ""
    if shots:
        sh = '<section class="pp-sec" aria-labelledby="s3"><span class="mono">03. Aperçus</span><h2 class="sr-only" id="s3">Aperçus du projet</h2><div class="shots n%d">' % len(shots) + "".join(f'<figure class="reveal"><img src="{img(i)}" alt="{e(a)}" loading="lazy" decoding="async"></figure>' for i, a in shots) + "</div></section>"
    if d.get("video"):
        vurl, vlabel = d["video"]
        sh += f'<section class="pp-sec" aria-labelledby="s3v"><span class="mono">Reel Instagram</span><h2 class="sr-only" id="s3v">{e(vlabel)}</h2><div class="reel reveal"><video controls preload="none" playsinline aria-label="{e(vlabel)}" src="{e(vurl)}"></video></div></section>'
    if d.get("downloads"):
        cards = "".join(f'<a class="dl reveal" href="{e(u)}" target="_blank" rel="noopener"><i style="background:{c}" aria-hidden="true"></i><span class="mono">{e(sub)}</span><b>{e(t)}</b><span class="go" aria-hidden="true">Ouvrir la fiche <span class="sq" aria-hidden="true"><i></i></span></span></a>' for t, sub, c, u in d["downloads"])
        sh += f'<section class="pp-sec" aria-labelledby="s3"><span class="mono">03. Les fiches à télécharger</span><h2 class="sr-only" id="s3">Les quatre fiches</h2><div class="dls">{cards}</div></section>'
    lk = d.get("link")
    link_btn = cover_html = live_card = ""
    cover_img = f'<img class="pp-cover" src="{img(cov)}" alt="{e(cov_alt)}" width="1200" height="750" fetchpriority="high" decoding="async">'
    if lk:
        dom = lk[0].split("://", 1)[-1].rstrip("/")
        link_btn = f'<div class="pp-cta"><a class="btn primary" href="{e(lk[0])}" target="_blank" rel="noopener">{e(lk[1])} <span class="sq" aria-hidden="true"><i></i></span></a><span class="mono pp-url">{e(dom)}</span></div>'
        cover_html = f'<a class="pp-cover-link" href="{e(lk[0])}" target="_blank" rel="noopener" tabindex="-1" aria-hidden="true">{cover_img}<span class="pp-cover-pill">{e(lk[1])} <span class="sq"><i></i></span></span></a>'
        live_card = f'<a class="live reveal" href="{e(lk[0])}" target="_blank" rel="noopener"><div><span class="mono">Le projet est en ligne</span><h3 class="h3">{e(lk[1])}</h3><span class="mono live-url">{e(dom)}</span></div><span class="arrow" aria-hidden="true"><i></i></span></a>'
    else:
        cover_html = cover_img
    res_t, res = d["res"]
    stats = "".join(f'<div class="card rstat reveal"><b>{e(n)}</b><span class="muted-l">{e(l)}</span></div>' for n, l in res)
    quote = '<div class="card quote reveal"><p class="serif">D’abord comprendre le sujet et à qui on parle, ensuite choisir le format.</p><span class="mono">Ma méthode</span></div>' if d["quote"] else ""
    nx = d["nxt"]
    s += f'''<main id="contenu" class="pp">
<header class="pp-head">
<a class="back" href="{{P}}projets/">← Tous les projets</a>
<span class="mono">Étude de cas · {e(d["kicker"])}</span>
<h1 class="pp-title">{e(d["title"])}</h1>
<p class="pp-lead muted-l">{e(d["lead"])}</p>
{link_btn}
{cover_html}
<div class="pp-meta card">{meta}</div>
</header>
<section class="pp-sec two" aria-labelledby="s1"><div><span class="mono">01. Contexte</span><h2 class="h2s" id="s1">{e(ctx_t)}</h2></div><div class="art">{"".join(f"<p>{e(x)}</p>" for x in ctx_p)}</div></section>
<section class="pp-sec" aria-labelledby="s2"><span class="mono">02. Approche</span><h2 class="h2s" id="s2">{e(steps_t)}</h2><div class="steps n{len(steps)}">{st}</div></section>
{sh}
<section class="pp-sec" aria-labelledby="s4"><span class="mono">04. Résultat</span><h2 class="h2s" id="s4">{e(res_t)}</h2><div class="rstats n{len(res)}">{stats}</div>{quote}</section>
{live_card}
<a class="next reveal" href="{{P}}work/{nx}/"><div><span class="mono">Projet suivant</span><h3 class="h3">{e(SHORT[nx])}</h3></div><span class="arrow" aria-hidden="true"><i></i></span></a>
<footer class="pp-foot muted-s"><span>© 2026 Massimo Feltrin</span><a href="{{H}}">← Retour à l’accueil</a></footer>
{CONTACT}
</main>
<script src="{{P}}assets/js/main.js" defer></script>
</body>
</html>
'''
    write(path, finish(s, 2))

def projets():
    path = "/projets/"
    title = "Projets en communication, marketing et web | Massimo Feltrin"
    desc = "Tous les projets de Massimo Feltrin : communication, marketing digital, sites web, identité visuelle, rédaction et projets personnels, de 2016 à 2026."
    allp = list(LIST)
    recents = ["bureau-3d","appli-revision","asm-stats","atlas-totalenergies","punchline","fiches-revision","coupe-na","solymea","tan","volcom","urban-revolution","lunesse","iprade","gerontobservatoire","jaufertie"]  # du plus récent au plus ancien
    allp.sort(key=lambda p: recents.index(p[0]))
    cards = "".join(f'<div class="pc" data-cat="{c}">{proj_card(sl, cv, al, t, sb)}</div>' for sl, cv, al, t, sb, c in allp)
    chips = "".join(f'<button type="button" class="fchip{" on" if k=="all" else ""}" data-f="{k}" aria-pressed="{"true" if k=="all" else "false"}">{t}</button>' for k, t in [("all","Tous"),("web","Sites web &amp; UX/UI"),("red","Rédaction"),("id","Identité &amp; graphisme"),("com","Communication &amp; marketing")])
    ld = {"@context":"https://schema.org","@graph":[
      {"@type":"CollectionPage","@id":SITE+path+"#page","name":"Tous mes projets","url":SITE+path,"description":desc,"inLanguage":"fr-FR","isPartOf":{"@id":SITE+"/#website"}},
      ld_breadcrumb([("Accueil","/"),("Projets","/projets/")]),
      {"@type":"ItemList","itemListElement":[{"@type":"ListItem","position":i+1,"url":f"{SITE}/work/{p[0]}/","name":p[3]} for i,p in enumerate(allp)]}]}
    s = head(title, desc, path, jsonld=ld)
    s += '<div id="top"></div>' + nav("projets")
    s += f'''<main id="contenu">
<section class="section" aria-labelledby="t-all"><div class="head"><h1 class="h2 big" id="t-all"><span>Tous mes</span><em>projets</em></h1><span class="mono">2021 – 2026</span></div>
<p class="sr-only">Communication, marketing, identité visuelle, sites web et projets personnels.</p>
<div class="filters" role="group" aria-label="Filtrer par catégorie">{chips}</div>
<div class="grid2" id="grid">{cards}</div></section>
{CONTACT}
</main>
<script src="{{P}}assets/js/main.js" defer></script>
</body>
</html>
'''
    write(path, finish(s, 1))

def not_found():
    s = head("Page introuvable | Massimo Feltrin", "Cette page n’existe pas.", "/404.html", robots="noindex,follow", canonical=False)
    s += nav("") + '''<main id="contenu" style="min-height:60vh;justify-content:center;align-items:flex-start"><p class="mono">Erreur 404</p><h1 class="h2 big"><span>Page</span><em>introuvable</em></h1><p class="muted-l">Le lien est peut-être ancien. Retournez à l’accueil ou parcourez les projets.</p><div class="btns"><a class="btn primary" href="{H}">Accueil</a><a class="btn ghost" href="{P}projets/">Voir les projets</a></div></main><script src="{P}assets/js/main.js" defer></script></body></html>'''
    # chemins absolus : la 404 peut être servie depuis n'importe quelle URL
    base = (urlparse(SITE).path.rstrip("/") or "") + "/"
    s = s.replace("{P}", base).replace("{H}", base)
    (ROOT / "404.html").write_text(bust(s), encoding="utf-8")

def seo_files():
    urls = [("/", "1.0")] + [("/projets/", "0.9")] + [(f"/work/{x}/", "0.8") for x in ORDER]
    today = __import__("datetime").date.today().isoformat()
    sm = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "".join(f"  <url><loc>{SITE}{u}</loc><lastmod>{today}</lastmod></url>\n" for u, p in urls) + "</urlset>\n"
    (ROOT / "sitemap.xml").write_text(sm, encoding="utf-8")
    (ROOT / "robots.txt").write_text(f"User-agent: *\nAllow: /\n\nSitemap: {SITE}/sitemap.xml\n", encoding="utf-8")
    (ROOT / ".nojekyll").write_text("", encoding="utf-8")
    man = {"name": "Massimo Feltrin, portfolio", "short_name": "M. Feltrin", "lang": "fr", "start_url": "./", "display": "browser",
           "background_color": "#ffffff", "theme_color": "#ffffff",
           "icons": [{"src": "assets/img/icon-192.png", "sizes": "192x192", "type": "image/png"}]}
    (ROOT / "site.webmanifest").write_text(json.dumps(man, ensure_ascii=False, indent=1), encoding="utf-8")

if __name__ == "__main__":
    home(); projets(); [project_page(x) for x in ORDER]; not_found(); seo_files()
    print("ok", SITE)
