#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Générateur du site Novéo Clean Services.

  python3 build.py                 -> dist/  (production, https://noveoclean.fr/, indexable)
  python3 build.py --preview       -> docs/  (aperçu GitHub Pages, /noveo-clean-site/, noindex, formulaire simulé)
"""
import os, sys, json, shutil, html, re, datetime, hashlib
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))
from data import *  # noqa

ROOT = os.path.dirname(os.path.abspath(__file__))
PREVIEW = '--preview' in sys.argv
BASE = '/noveo-clean-site/' if PREVIEW else '/'
OUT = os.path.join(ROOT, 'docs' if PREVIEW else 'dist')
TODAY = datetime.date.today().isoformat()
SIZES = json.load(open(os.path.join(ROOT, 'assets/img/sizes.json')))
VER = hashlib.md5((open(os.path.join(ROOT, 'src/site.css')).read() + open(os.path.join(ROOT, 'src/site.js')).read()).encode()).hexdigest()[:8]
E = html.escape
PAGES = []  # (path, lastmod) pour le sitemap

def u(p=''):
    return BASE + p.lstrip('/')

def absu(p=''):
    return DOMAIN + '/' + p.lstrip('/')

# ---------------------------------------------------------------- icônes
I = {
 'star': '<svg viewBox="0 0 20 20" fill="currentColor" aria-hidden="true"><path d="M10 1.5l2.6 5.4 5.9.8-4.3 4.1 1 5.9L10 15l-5.2 2.7 1-5.9L1.5 7.7l5.9-.8z"/></svg>',
 'check': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M20 6L9 17l-5-5"/></svg>',
 'phone': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1.9.4 1.8.7 2.7a2 2 0 0 1-.5 2.1L8 9.8a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.4c.9.3 1.8.6 2.7.7a2 2 0 0 1 1.7 2z"/></svg>',
 'wa': '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 2a10 10 0 0 0-8.6 15l-1.4 5 5.1-1.3A10 10 0 1 0 12 2zm0 18.2a8.2 8.2 0 0 1-4.2-1.2l-.3-.2-3 .8.8-2.9-.2-.3A8.2 8.2 0 1 1 12 20.2zm4.5-6.1c-.2-.1-1.5-.7-1.7-.8s-.4-.1-.6.1-.7.8-.8 1-.3.2-.5.1a6.7 6.7 0 0 1-3.3-2.9c-.3-.4.3-.4.7-1.4.1-.2 0-.3 0-.4l-.8-1.8c-.2-.5-.4-.4-.6-.4h-.5a1 1 0 0 0-.7.3 3 3 0 0 0-.9 2.2 5.2 5.2 0 0 0 1.1 2.7 11.8 11.8 0 0 0 4.5 4c1.7.7 2.3.8 3.2.6a2.7 2.7 0 0 0 1.8-1.2 2.2 2.2 0 0 0 .2-1.3c-.1-.1-.3-.2-.5-.3z"/></svg>',
 'arrow': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg>',
 'pin': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 22s7-6.2 7-12a7 7 0 0 0-14 0c0 5.8 7 12 7 12z"/><circle cx="12" cy="10" r="2.5"/></svg>',
 'spark': '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 1.5c.6 4.9 2.2 8.4 9.5 10.5-7.3 2.1-8.9 5.6-9.5 10.5-.6-4.9-2.2-8.4-9.5-10.5C9.8 9.9 11.4 6.4 12 1.5z"/></svg>',
 'chev': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M6 9l6 6 6-6"/></svg>',
 'mail': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="2" y="4" width="20" height="16" rx="2"/><path d="M22 6l-10 7L2 6"/></svg>',
 'clock': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><circle cx="12" cy="12" r="10"/><path d="M12 6v6l4 2"/></svg>',
 'doc': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"/><path d="M14 2v6h6M9 13h6M9 17h4"/></svg>',
 'drop': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 2.7S5 10 5 14.5a7 7 0 0 0 14 0C19 10 12 2.7 12 2.7z"/></svg>',
 'shield': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"/><path d="M9 12l2 2 4-4"/></svg>',
 'euro': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><path d="M18 7a7 7 0 1 0 0 10M4 10h10M4 14h10"/></svg>',
 'user': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="12" cy="8" r="4"/><path d="M4 21a8 8 0 0 1 16 0"/></svg>',
 'cal': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="3" y="4" width="18" height="18" rx="2"/><path d="M16 2v4M8 2v4M3 10h18"/></svg>',
 'leaf': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M11 20A7 7 0 0 1 9.8 6.1C15.5 5 17 4.5 19 2c1 2 2 4.2 2 8 0 5.5-4.8 10-10 10z"/><path d="M2 21c0-3 1.9-5.4 5.1-6"/></svg>',
 'home': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M3 10.5L12 3l9 7.5V21H3z"/><path d="M9 21v-7h6v7"/></svg>',
 'wind': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><path d="M3 8h11a3 3 0 1 0-3-3M3 12h15a3 3 0 1 1-3 3M3 16h8"/></svg>',
 'store': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M3 9l1.5-5h15L21 9M3 9h18v2a3 3 0 0 1-6 0 3 3 0 0 1-6 0 3 3 0 0 1-6 0zM5 13v8h14v-8"/></svg>',
}
G_LOGO = '<svg class="g-logo" viewBox="0 0 48 48" aria-label="Google"><path fill="#FFC107" d="M43.6 20.5H42V20H24v8h11.3C33.7 32.7 29.2 36 24 36c-6.6 0-12-5.4-12-12s5.4-12 12-12c3.1 0 5.8 1.2 7.9 3.1l5.7-5.7C34 6.1 29.3 4 24 4 12.9 4 4 12.9 4 24s8.9 20 20 20 20-8.9 20-20c0-1.3-.1-2.4-.4-3.5z"/><path fill="#FF3D00" d="M6.3 14.7l6.6 4.8C14.7 15.1 19 12 24 12c3.1 0 5.8 1.2 7.9 3.1l5.7-5.7C34 6.1 29.3 4 24 4 16.3 4 9.7 8.3 6.3 14.7z"/><path fill="#4CAF50" d="M24 44c5.2 0 9.9-2 13.4-5.2l-6.2-5.2C29.2 35.1 26.7 36 24 36c-5.2 0-9.6-3.3-11.3-8l-6.5 5C9.5 39.6 16.2 44 24 44z"/><path fill="#1976D2" d="M43.6 20.5H42V20H24v8h11.3c-.8 2.2-2.2 4.2-4.1 5.6l6.2 5.2C37 39.2 44 34 44 24c0-1.3-.1-2.4-.4-3.5z"/></svg>'
def stars(n=5):
    return '<span class="stars" role="img" aria-label="%d étoiles sur 5">%s</span>' % (n, I['star'] * n)
TILE_ICONS = ['drop', 'check', 'shield', 'spark', 'home', 'wind', 'leaf', 'store']

# ---------------------------------------------------------------- images
def srcset(name):
    out = []
    for w in (480, 960, 1600):
        if os.path.exists(os.path.join(ROOT, f'assets/img/{name}-{w}.webp')):
            out.append(f"{u(f'assets/img/{name}-{w}.webp')} {w}w")
    return ', '.join(out)

def img(name, alt='', sizes='(max-width: 760px) 100vw, 50vw', eager=False, cls=''):
    w, h = SIZES[name]
    small = u(f'assets/img/{name}-960.webp') if os.path.exists(os.path.join(ROOT, f'assets/img/{name}-960.webp')) else u(f'assets/img/{name}-480.webp')
    attrs = 'fetchpriority="high"' if eager else 'loading="lazy" decoding="async"'
    c = f' class="{cls}"' if cls else ''
    return f'<img{c} src="{small}" srcset="{srcset(name)}" sizes="{sizes}" width="{w}" height="{h}" alt="{E(alt)}" {attrs}>'

def img_url(name, w=960):
    return absu(f'assets/img/{name}-{w}.webp')

# ---------------------------------------------------------------- tête de page
def head(title, desc, path, image='fred-perche', schema=None, extra_head=''):
    canon = absu(path)
    robots = 'noindex, nofollow' if PREVIEW else 'index, follow, max-image-preview:large'
    gtm = ''
    if GTM_ID and not PREVIEW:
        gtm = f"""<script>(function(w,d,s,l,i){{w[l]=w[l]||[];w[l].push({{'gtm.start':new Date().getTime(),event:'gtm.js'}});var f=d.getElementsByTagName(s)[0],j=d.createElement(s),dl=l!='dataLayer'?'&l='+l:'';j.async=true;j.src='https://www.googletagmanager.com/gtm.js?id='+i+dl;f.parentNode.insertBefore(j,f);}})(window,document,'script','dataLayer','{GTM_ID}');</script>"""
    else:
        gtm = '<!-- Google Tag Manager : renseigner GTM_ID dans src/data.py -->'
    ld = ''
    for s in (schema or []):
        ld += '<script type="application/ld+json">' + json.dumps(s, ensure_ascii=False, separators=(',', ':')) + '</script>\n'
    return f"""<!DOCTYPE html>
<html lang="fr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{E(title)}</title>
<meta name="description" content="{E(desc)}">
<meta name="robots" content="{robots}">
<link rel="canonical" href="{canon}">
<meta name="theme-color" content="#0b3d73">
<meta property="og:type" content="website">
<meta property="og:locale" content="fr_FR">
<meta property="og:site_name" content="{BRAND}">
<meta property="og:title" content="{E(title)}">
<meta property="og:description" content="{E(desc)}">
<meta property="og:url" content="{canon}">
<meta property="og:image" content="{img_url(image)}">
<link rel="icon" href="{u('favicon.ico')}" sizes="48x48">
<link rel="icon" href="{u('assets/img/icon-192.png')}" type="image/png" sizes="192x192">
<link rel="apple-touch-icon" href="{u('assets/img/icon-180.png')}">
<link rel="preload" href="{u('assets/fonts/jakarta.woff2')}" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="{u('assets/fonts/lora.woff2')}" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{u('assets/css/site.css')}?v={VER}">
{extra_head}{gtm}
{ld}</head>
"""

def org_schema():
    return {
        "@context": "https://schema.org", "@type": "HomeAndConstructionBusiness", "@id": DOMAIN + "/#entreprise",
        "name": BRAND, "url": DOMAIN + "/", "telephone": PHONE_INTL, "email": EMAIL,
        "image": img_url('fred-perche'), "logo": absu('assets/img/logo-noveo.png'),
        "description": "Nettoyage de vitres et baies vitrées, toitures et façades, vérandas, vitrines et terrasses autour d'Aix-en-Provence.",
        "address": {"@type": "PostalAddress", "streetAddress": STREET, "postalCode": POSTCODE, "addressLocality": CITY, "addressRegion": "Provence-Alpes-Côte d'Azur", "addressCountry": "FR"},
        "geo": {"@type": "GeoCoordinates", "latitude": GEO[0], "longitude": GEO[1]},
        "areaServed": [{"@type": "City", "name": c} for c in ZONE_ALL],
        "openingHoursSpecification": [
            {"@type": "OpeningHoursSpecification", "dayOfWeek": ["Monday","Tuesday","Wednesday","Thursday","Friday","Saturday"], "opens": "06:00", "closes": "23:00"},
            {"@type": "OpeningHoursSpecification", "dayOfWeek": "Sunday", "opens": "08:00", "closes": "20:00"}],
        "sameAs": [GMB_URL, FACEBOOK], "founder": {"@type": "Person", "name": OWNER},
        "identifier": {"@type": "PropertyValue", "propertyID": "SIRET", "value": SIRET.replace(' ', '')},
    }

def crumbs_schema(items):
    return {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": i + 1, "name": n, "item": absu(p)} for i, (n, p) in enumerate(items)]}

def faq_schema(faq):
    return {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq]}

# ---------------------------------------------------------------- en-tête / pied
def header(current=''):
    svc_links = ''.join(
        f'<a href="{u(s["url"])}">{img(s["img"], "", "46px")}<span>{E(s["nav"])}<small>{E(s["card"][:58].rsplit(" ",1)[0])}…</small></span></a>'
        for s in ALL_SERVICES)
    city_links = ''.join(f'<a href="{u(c["slug"] + "/")}"><span>{E(c["name"])}<small>{E(c["cp"])}</small></span></a>' for c in CITIES)
    m_svc = ''.join(f'<a href="{u(s["url"])}">{E(s["nav"])}</a>' for s in ALL_SERVICES)
    m_city = ''.join(f'<a href="{u(c["slug"] + "/")}">{E(c["name"])}</a>' for c in CITIES)
    return f"""<body>
{'' if not (GTM_ID and not PREVIEW) else f'<noscript><iframe src="https://www.googletagmanager.com/ns.html?id={GTM_ID}" height="0" width="0" style="display:none;visibility:hidden"></iframe></noscript>'}
<a class="skip" href="#contenu">Aller au contenu</a>
<header class="hdr">
 <div class="wrap hdr-in">
  <a class="logo" href="{u()}" aria-label="{BRAND}, accueil"><img src="{u('assets/img/logo-noveo.webp')}" width="600" height="223" alt="{BRAND}"></a>
  <nav class="nav" aria-label="Navigation principale">
   <div class="dd"><button type="button" aria-expanded="false">Prestations {I['chev']}</button><div class="dd-panel">{svc_links}</div></div>
   <a href="{u('nos-realisations/')}">Réalisations</a>
   <a href="{u('#avis') if current!='home' else '#avis'}">Avis</a>
   <div class="dd"><button type="button" aria-expanded="false">Zones {I['chev']}</button><div class="dd-panel cities">{city_links}</div></div>
   <a href="{u('a-propos/')}">À propos</a>
   <a href="{u('blog/')}">Conseils</a>
  </nav>
  <div class="hdr-cta">
   <a class="hdr-tel" href="tel:{PHONE_INTL}">{I['phone']}{PHONE}</a>
   <a class="btn btn-primary btn-sm" href="#devis">Devis gratuit</a>
  </div>
  <button class="burger" type="button" aria-label="Menu" aria-expanded="false"><span></span></button>
 </div>
</header>
<nav class="mnav" aria-label="Menu mobile">
 <h5>Prestations</h5>{m_svc}
 <h5>Le site</h5><a href="{u('nos-realisations/')}">Réalisations</a><a href="{u('#avis')}">Avis clients</a><a href="{u('a-propos/')}">À propos</a><a href="{u('blog/')}">Conseils</a><a href="{u('contact-entreprise-de-nettoyage-aix-en-provence/')}">Contact</a>
 <h5>Zones</h5>{m_city}
 <a class="btn btn-primary" href="#devis">Demander un devis gratuit</a>
</nav>
<main id="contenu">
"""

def footer():
    svc = ''.join(f'<li><a href="{u(s["url"])}">{E(s["nav"])}</a></li>' for s in ALL_SERVICES)
    zones = ''.join(f'<a href="{u(c["slug"] + "/")}">{E(c["name"])}</a>' for c in CITIES)
    hours = ''.join(f'<li>{a} : {b}</li>' for a, b in HOURS_PHONE)
    return f"""</main>
<footer class="ftr">
 <div class="wrap ftr-grid">
  <div>
   <a class="logo" href="{u()}"><img src="{u('assets/img/logo-noveo-blanc.webp')}" width="600" height="223" alt="{BRAND}" loading="lazy"></a>
   <p>Nettoyage de vitres, toitures et façades, mais aussi vérandas, vitrines et terrasses, pour les particuliers et les professionnels.</p>
   <a class="ftr-rating" href="{GMB_URL}" rel="noopener" target="_blank">{G_LOGO} {RATING}/5 {stars()} <span style="font-weight:500;color:#9fb0c6">{REVIEW_COUNT} avis</span></a>
  </div>
  <div><h4>Prestations</h4><ul>{svc}</ul></div>
  <div><h4>Zones d’intervention</h4><div class="zones">{zones}</div>
   <h4 style="margin-top:26px">Infos</h4><ul><li><a href="{u('nos-realisations/')}">Réalisations</a></li><li><a href="{u('a-propos/')}">À propos</a></li><li><a href="{u('blog/')}">Conseils</a></li></ul></div>
  <div><h4>Contact</h4><ul>
   <li><a href="tel:{PHONE_INTL}">{PHONE}</a> · appel, SMS, WhatsApp</li>
   <li><a href="mailto:{EMAIL}">{EMAIL}</a></li>
   <li>{STREET}, {POSTCODE} {CITY}</li>
   {hours}<li>{HOURS_WORK}</li>
   <li><a href="{u('contact-entreprise-de-nettoyage-aix-en-provence/')}">Page contact</a></li></ul></div>
 </div>
 <div class="wrap ftr-bottom">
  <span>© {datetime.date.today().year} {BRAND} · {OWNER}, entrepreneur individuel · SIRET {SIRET}</span>
  <nav><a href="{u('mentions-legales/')}">Mentions légales</a><a href="{u('confidentialite/')}">Confidentialité</a><a href="{FACEBOOK}" rel="noopener" target="_blank">Facebook</a></nav>
 </div>
</footer>
<div class="mbar">
 <a class="t" href="tel:{PHONE_INTL}">{I['phone']}Appeler</a>
 <a class="w" href="{WHATSAPP}" rel="noopener" target="_blank">{I['wa']}WhatsApp</a>
 <a class="q" href="#devis">{I['doc']}Devis gratuit</a>
</div>
<script src="{u('assets/js/site.js')}?v={VER}" defer></script>
</body>
</html>
"""

# ---------------------------------------------------------------- briques
def eyebrow(t):
    return f'<span class="eyebrow">{I["spark"]}{t}</span>'

def sec_head(eb, h2, p='', center=False):
    return f'<div class="sec-head{" center" if center else ""} rv">{eyebrow(eb)}<h2>{h2}</h2>{f"<p>{p}</p>" if p else ""}</div>'

def proof_list(items=None):
    items = items or [f'{RATING}/5 sur {REVIEW_COUNT} avis Google', 'Devis gratuit, réponse sous 24 h', 'Crédit d’impôt 50 % sur les vitres']
    return '<ul class="proof">' + ''.join(f'<li>{I["check"]}{t}</li>' for t in items) + '</ul>'

def float_rating():
    return f'<a class="float float-rating" href="{GMB_URL}" target="_blank" rel="noopener">{G_LOGO}<b>{RATING}</b><span>{stars()}<small>{REVIEW_COUNT} avis Google</small></span></a>'

PALETTE = ['#0b3d73', '#2f7cf0', '#1f9d6b', '#c2410c', '#7c3aed', '#0e7490', '#b45309', '#be185d']
def avatar(n):
    c = PALETTE[sum(map(ord, n)) % len(PALETTE)]
    return f'<span class="avatar" style="background:{c}">{E(n[0])}</span>'

def review_card(r, hidden=False):
    return f"""<article class="rev{' hidden' if hidden else ''}"><div class="rev-top">{avatar(r['n'])}<div><b>{E(r['n'])}</b><small>{stars(r['s'])} · {E(r['d'])}</small></div>{G_LOGO}</div><p>{E(r['t'])}</p></article>"""

def reviews_section(revs, title=None, all_link=True, alt=True, more=None):
    title = title or f'Noté {RATING} sur 5 <em>par {REVIEW_COUNT} clients</em>'
    cards = ''.join(review_card(r) for r in revs)
    if more:
        cards += ''.join(review_card(r, hidden=True) for r in more)
    btn = f'<button class="btn btn-ghost rev-more" type="button" data-more-reviews>Lire les {len(more)} autres avis</button>' if more else ''
    tot = sum(STAR_COUNTS.values())
    bars = ''.join(f'<div><span>{k}</span><i><b style="width:{round(100*v/tot)}%"></b></i><span>{v}</span></div>' for k, v in sorted(STAR_COUNTS.items(), reverse=True))
    return f"""<section class="sec{' sec-alt' if alt else ''}" id="avis"><div class="wrap">
{sec_head('Avis Google', title, 'Avis laissés par des clients sur la fiche Google de l’entreprise. Orthographe corrigée, noms abrégés.')}
<div class="reviews-grid">
 <aside class="rating-card rv"><div style="display:flex;align-items:center;gap:10px;font-weight:700;color:var(--ink)">{G_LOGO} Avis Google</div>
  <div class="rating-big">{RATING}<small>/5</small></div>{stars()}
  <div class="bars">{bars}</div>
  <p>{REVIEW_COUNT} avis. Le plus souvent cités : le soin du détail, la ponctualité et la propreté laissée après le passage.</p>
  <a class="btn btn-primary" href="{GMB_URL}" target="_blank" rel="noopener">Voir la fiche Google {I['arrow']}</a>
 </aside>
 <div><div class="rev-list">{cards}</div>{btn}</div>
</div></div></section>"""

def ticker():
    picks = [r for r in REVIEWS if 40 < len(r['t'])]
    quotes = []
    for r in picks[:14]:
        s = re.split(r'(?<=[.!])\s', r['t'])[0]
        if len(s) > 95: s = s[:92].rsplit(' ', 1)[0] + '…'
        quotes.append(f'<span class="ticker-item">{stars()}<em>« {E(s)} »</em><span>{E(r["n"])}</span></span>')
    row = ''.join(quotes)
    return f'<div class="ticker"><div class="ticker-track"><div style="display:contents">{row}</div><div style="display:contents" aria-hidden="true">{row}</div></div></div>'

def steps(items=None, four=False, navy=False):
    items = items or [
        ('Vous nous écrivez', 'Formulaire, appel, SMS ou WhatsApp. Des photos aident à préparer le devis.'),
        ('Réponse sous 24 h', 'Nous convenons d’un passage pour voir le chantier ; pour quelques vitres, des photos suffisent parfois.'),
        ('Intervention et contrôle', 'Nous vérifions chaque surface avec vous avant de partir. Une trace oubliée ? Nous repassons.'),
    ]
    st = ''.join(f'<div class="step rv"><h3>{E(a)}</h3><p>{E(b)}</p></div>' for a, b in items)
    return f'<div class="steps{" four" if four or len(items)==4 else ""}">{st}</div>'

def tiles(items, four=False):
    out = ''
    for k, (a, b) in enumerate(items):
        out += f'<div class="tile rv"><span class="ic">{I[TILE_ICONS[k % len(TILE_ICONS)]]}</span><h3>{E(a)}</h3><p>{E(b)}</p></div>'
    return f'<div class="tiles{" four" if four else ""}">{out}</div>'

def faq_block(faq, title='Questions fréquentes'):
    items = ''.join(f'<details><summary>{E(q)}</summary><p>{E(a)}</p></details>' for q, a in faq)
    return f'<section class="sec"><div class="wrap">{sec_head("FAQ", title, center=True)}<div class="faq">{items}</div></div></section>'

def cta_band(title='Un devis pour vos vitres, votre toiture ou votre façade ?', text='Réponse sous 24 h. Appel, SMS ou WhatsApp : c’est Frédéric qui répond.'):
    return f"""<section class="sec-tight"><div class="wrap"><div class="cta-band rv"><div><h2>{title}</h2><p>{text}</p></div>
<div class="btns"><a class="btn btn-white" href="#devis">{I['doc']}Demander un devis</a><a class="btn btn-wa" href="{WHATSAPP}" target="_blank" rel="noopener">{I['wa']}WhatsApp</a></div></div></div></section>"""

def gallery(items, wide_first=True):
    out = ''
    for k, (name, cap) in enumerate(items):
        wides = (4 - len(items) % 4) % 4  # cases élargies pour que la grille de 4 colonnes reste pleine
        wide = ' class="wide"' if k < wides else ''
        out += f'<figure{wide}>{img(name, cap, "(max-width:760px) 50vw, 25vw")}<figcaption>{E(cap)}</figcaption></figure>'
    return f'<div class="gallery rv">{out}</div>'

def before_after(a, b, alt):
    return f"""<div class="ba rv">{img(a, alt + ' (avant)', '(max-width:1080px) 100vw, 640px')}{img(b, alt + ' (après)', '(max-width:1080px) 100vw, 640px', cls='after')}
<span class="lbl l">Avant</span><span class="lbl r">Après</span><span class="handle"></span>
<input type="range" min="0" max="100" value="50" aria-label="Glisser pour comparer avant et après"></div>"""

def mini_services(exclude=None):
    out = ''
    for s in ALL_SERVICES:
        if s['key'] == exclude: continue
        out += f'<a href="{u(s["url"])}">{img(s["img"], "", "58px")}<span>{E(s["nav"])}<small>{E(s["card"])}</small></span></a>'
    return f'<div class="mini-svc">{out}</div>'

def map_svg():
    # (nom, lat, lon, principale, position de l'étiquette)
    pts = [("Aix-en-Provence",43.529,5.447,1,'r'),("Martigues",43.405,5.048,1,'r'),("Carry-le-Rouet",43.331,5.152,0,'b'),("Sausset",43.331,5.108,0,'t'),
           ("Ensuès",43.354,5.203,0,'r'),("Châteauneuf",43.383,5.164,0,'r'),("Bouc-Bel-Air",43.452,5.414,1,'l'),("Gardanne",43.455,5.469,0,'r'),("Fuveau",43.452,5.561,0,'b'),
           ("Pélissanne",43.632,5.151,0,'r'),("Ventabren",43.538,5.296,0,'b'),("Venelles",43.597,5.482,0,'r'),("Rognes",43.663,5.347,0,'r'),("Saint-Cannat",43.620,5.297,0,'l'),
           ("Pertuis",43.694,5.502,1,'b'),("Cadenet",43.735,5.375,1,'t'),("La Tour-d’Aigues",43.726,5.550,0,'t')]
    W, H = 600, 540
    X = lambda lon: (lon - 4.95) / (5.66 - 4.95) * W
    Y = lambda lat: (43.79 - lat) / (43.79 - 43.24) * H
    coast = [(4.95,43.42),(5.02,43.36),(5.05,43.335),(5.09,43.326),(5.13,43.33),(5.17,43.328),(5.22,43.345),(5.27,43.355),(5.31,43.345),(5.34,43.315),(5.37,43.29),(5.42,43.24)]
    sea = 'M0,%d ' % H + ' '.join('L%.0f,%.0f' % (X(a), Y(b)) for a, b in coast) + f' L{W},{H} Z'
    etang = f'<ellipse cx="{X(5.12):.0f}" cy="{Y(43.48):.0f}" rx="46" ry="34" fill="#cfe2fb"/>'
    durance = 'M0,%.0f C %.0f,%.0f %.0f,%.0f %.0f,%.0f S %.0f,%.0f %d,%.0f' % (Y(43.775), X(5.15), Y(43.765), X(5.30), Y(43.715), X(5.40), Y(43.708), X(5.55), Y(43.685), W, Y(43.665))
    dots = ''; labels = ''
    for n, la, lo, big, pos in pts:
        x, y = X(lo), Y(la)
        r = 7 if big else 4.5
        dots += f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r+6}" fill="#2f7cf0" opacity=".14"/><circle cx="{x:.0f}" cy="{y:.0f}" r="{r}" fill="{"#0b3d73" if big else "#2f7cf0"}" stroke="#fff" stroke-width="2"/>'
        fs = 15 if big else 11.5
        dx, dy, anc = {'r': (r + 7, 4, 'start'), 'l': (-r - 7, 4, 'end'), 't': (0, -r - 7, 'middle'), 'b': (0, r + 15, 'middle')}[pos]
        labels += f'<text x="{x+dx:.0f}" y="{y+dy:.0f}" text-anchor="{anc}" font-size="{fs}" font-weight="{700 if big else 600}" fill="{"#0c1d33" if big else "#3d5068"}" paint-order="stroke" stroke="#eef4fc" stroke-width="3">{n}</text>'
    mx, my = X(5.37), Y(43.30)
    return f"""<svg viewBox="0 0 {W} {H}" role="img" aria-label="Carte de la zone d’intervention entre Aix-en-Provence, la Côte Bleue et le Sud Luberon" font-family="Jakarta,system-ui,sans-serif">
<path d="{sea}" fill="#bcd6f7"/>{etang}<path d="{durance}" fill="none" stroke="#9cc3f2" stroke-width="5" stroke-linecap="round"/>
<text x="{X(5.12):.0f}" y="{Y(43.268):.0f}" font-family="Lora,serif" font-style="italic" font-size="16" fill="#5d86b8">Mer Méditerranée</text>
<text x="{X(5.12):.0f}" y="{Y(43.48)+4:.0f}" text-anchor="middle" font-family="Lora,serif" font-style="italic" font-size="11" fill="#5d86b8">Étang de Berre</text>
<text x="{X(5.06):.0f}" y="{Y(43.785):.0f}" font-family="Lora,serif" font-style="italic" font-size="11" fill="#5d86b8">Durance</text>
<circle cx="{mx:.0f}" cy="{my:.0f}" r="4" fill="#9aa9bb"/><text x="{mx+10:.0f}" y="{my+4:.0f}" font-size="12" fill="#7b8a9c">Marseille</text>
{dots}{labels}</svg>"""

def quote_form(source, preset=None, commune='', title='Votre devis gratuit', navy=True, bare=False):
    preview_attr = f' data-preview="{u("merci/")}"' if PREVIEW else ''
    opts = ''.join(f'<label class="opt"><input type="checkbox" name="Prestation[]" value="{E(l)}" data-k="{k}"{" checked" if k == preset else ""}><span>{E(l)}</span></label>' for k, l in FORM_SERVICES)
    hours = ''.join(f'<li>{a} : {b}</li>' for a, b in HOURS_PHONE)
    if preset in (None, 'vitres'):
        third = f'<li>{I["check"]}<span><b style="color:#fff">Crédit d’impôt</b><br>50 % sur le nettoyage de vitres des particuliers, avec l’avance immédiate.</span></li>'
    else:
        third = f'<li>{I["check"]}<span><b style="color:#fff">Visite gratuite</b><br>Nous passons voir le chantier avant d’établir le devis.</span></li>'
    note = '<p class="preview-note">Aperçu : l’envoi est simulé. Une fois en ligne, la demande arrive par e-mail.</p>' if PREVIEW else ''
    out = f"""<section class="sec sec-navy" id="devis"><div class="wrap quote">
<div class="quote-side rv">{eyebrow('Devis gratuit')}<h2>{title.replace('gratuit', '<em>gratuit</em>')}</h2>
 <p>Décrivez votre besoin en une minute. Nous vous répondons sous 24 h pour convenir d’un passage et établir le devis.</p>
 <ul class="checks">
  <li>{I['check']}<span><b style="color:#fff">Sans engagement</b><br>Le devis est gratuit, la visite aussi quand elle est nécessaire.</span></li>
  <li>{I['check']}<span><b style="color:#fff">Photos bienvenues</b><br>Elles aident à préparer la visite et le devis.</span></li>
  {third}
 </ul>
 <div class="contact-lines"><a href="tel:{PHONE_INTL}">{I['phone']}{PHONE}</a><a href="{WHATSAPP}" target="_blank" rel="noopener">{I['wa']}WhatsApp</a><a href="mailto:{EMAIL}">{I['mail']}{EMAIL}</a><div>{I['clock']}<span style="font-weight:500">Téléphone : lun.–sam. 6 h–23 h, dim. 8 h–20 h</span></div></div>
</div>
{{FORM_START}}<form class="form-card devis rv" id="form-devis" method="post" action="{u('contact.php')}" enctype="multipart/form-data"{preview_attr}>
 <h3>Votre projet en 3 étapes</h3>
 <div class="progress" aria-hidden="true"><span></span><span></span><span></span></div>
 <p class="f-alert" role="alert" hidden></p>
 <input type="hidden" name="Source" value="{E(source)}">
 <input type="hidden" name="_t" value="">
 <div class="hp" aria-hidden="true"><label>Ne pas remplir <input type="text" name="website" tabindex="-1" autocomplete="off"></label></div>
 <div class="f-step">
  <fieldset><legend>Que faut-il nettoyer ?</legend><div class="opts" data-need-one>{opts}</div></fieldset>
  <p class="f-err">Choisissez au moins une prestation.</p>
  <fieldset><legend>Vous êtes</legend><div class="opts">
   <label class="opt"><input type="radio" name="Client" value="Particulier" checked><span>Particulier</span></label>
   <label class="opt"><input type="radio" name="Client" value="Professionnel"><span>Professionnel</span></label></div></fieldset>
  <div class="f-nav"><button class="btn btn-primary" type="button" data-next>Continuer {I['arrow']}</button></div>
 </div>
 <div class="f-step">
  <div class="row"><div class="fld"><label for="f-ville">Commune</label><input id="f-ville" name="Localité" required value="{E(commune)}" autocomplete="address-level2" placeholder="Ex. Aix-en-Provence"></div>
  <div class="fld"><label for="f-cp">Code postal</label><input id="f-cp" name="Code postal" inputmode="numeric" pattern="[0-9]{{5}}" maxlength="5" autocomplete="postal-code" placeholder="13090"></div></div>
  <div class="row"><div class="fld"><label for="f-acces">Accès</label><select id="f-acces" name="Accès"><option>Plain-pied</option><option>Étage</option><option>Grande hauteur / difficile</option><option>Je ne sais pas</option></select></div>
  <div class="fld fld-freq"><label for="f-freq">Fréquence souhaitée</label><select id="f-freq" name="Fréquence"><option>Une fois</option><option>Mensuelle</option><option>Trimestrielle</option><option>Annuelle</option><option>Je ne sais pas</option></select></div></div>
  <div class="fld"><label for="f-msg">Votre besoin <i>(nombre de fenêtres, surface, délai…)</i></label><textarea id="f-msg" name="Message" placeholder="Ex. 8 fenêtres et 2 baies vitrées, maison à étage, avant fin janvier."></textarea></div>
  <div class="fld"><label for="f-photos">Photos <i>(facultatif, 5 maximum)</i></label><input id="f-photos" type="file" name="photos[]" accept="image/*" multiple></div>
  <p class="f-err">Indiquez la commune du chantier.</p>
  <div class="f-nav"><button class="btn btn-ghost" type="button" data-prev>Retour</button><button class="btn btn-primary" type="button" data-next>Continuer {I['arrow']}</button></div>
 </div>
 <div class="f-step">
  <div class="fld"><label for="f-nom">Nom et prénom</label><input id="f-nom" name="Nom" required autocomplete="name"></div>
  <div class="row"><div class="fld"><label for="f-tel">Téléphone</label><input id="f-tel" name="Téléphone" type="tel" required autocomplete="tel" pattern="[0-9 +.()-]{{10,}}"></div>
  <div class="fld"><label for="f-mail">E-mail <i>(facultatif)</i></label><input id="f-mail" name="Email" type="email" autocomplete="email"></div></div>
  <div class="fld"><label for="f-rappel">Quand vous rappeler ?</label><select id="f-rappel" name="Rappel"><option>Peu importe</option><option>Le matin</option><option>Le midi</option><option>En fin de journée</option></select></div>
  <p class="f-err">Indiquez votre nom et un numéro de téléphone valide.</p>
  <div class="f-nav"><button class="btn btn-ghost" type="button" data-prev>Retour</button><button class="btn btn-azur" type="submit">Envoyer ma demande</button></div>
  <p class="consent">Vos données servent uniquement à répondre à votre demande. <a href="{u('confidentialite/')}">Confidentialité</a>.</p>
 </div>
 {note}
</form>{{FORM_END}}
</div></section>"""
    return _split_form(out, bare)

def _split_form(html_, bare):
    if not bare:
        return html_.replace('{FORM_START}', '').replace('{FORM_END}', '')
    a = html_.index('{FORM_START}') + len('{FORM_START}'); b = html_.index('{FORM_END}')
    return '<div id="devis">' + html_[a:b] + '</div>'

def page(path, title, desc, body, image='fred-perche', schema=None, current=''):
    full = head(title, desc, path, image, schema) + header(current) + body + footer()
    dest = os.path.join(OUT, path, 'index.html') if path and not path.endswith('.html') else os.path.join(OUT, path or 'index.html')
    if not path: dest = os.path.join(OUT, 'index.html')
    os.makedirs(os.path.dirname(dest), exist_ok=True)
    open(dest, 'w').write(full)
    PAGES.append((path, TODAY))

def crumbs(items):
    out = [f'<a href="{u()}">Accueil</a>']
    for n, p in items[:-1]: out.append(f'<a href="{u(p)}">{E(n)}</a>')
    out.append(f'<span aria-current="page">{E(items[-1][0])}</span>')
    return '<nav class="crumbs" aria-label="Fil d’Ariane">' + ' <span aria-hidden="true">/</span> '.join(out) + '</nav>'

# ================================================================ PAGES
def build_home():
    bento = ''
    for k, s in enumerate(SERVICES):
        big = ' big' if k < 3 else ''
        badge = f'<span class="badge{" new" if s["badge"]=="Nouveau" else ""}">{E(s["badge"])}</span>' if s['badge'] else ''
        sizes = '(max-width:760px) 100vw, 33vw'
        bento += f'<a class="svc{big} rv" href="{u(s["url"])}">{img(s["img"], s["alt"], sizes)}{badge}<div class="svc-body"><h3>{E(s["nav"])}</h3><p>{E(s["card"])}</p><span class="go">Voir la prestation {I["arrow"]}</span></div></a>'
    more = ''.join(f'<a class="chip" href="{u(s["url"])}">{E(s["nav"])} {I["arrow"]}</a>' for s in SERVICES_MORE)
    q = REVIEWS[0]
    featured = [r for r in REVIEWS if len(r['t']) >= 120][:8]
    rest = [r for r in REVIEWS if r not in featured]
    cities = ''.join(f'<a class="city" href="{u(c["slug"] + "/")}">{I["pin"]}{E(c["name"])}</a>' for c in CITIES)
    others = ', '.join(z for z in ZONE_ALL if z not in [c['name'] for c in CITIES])
    faq = [
        ("Combien coûte un nettoyage de vitres ?", "Le prix dépend du nombre de vitres, de leur taille, de l’accès et de la fréquence. Nous vous répondons sous 24 h pour convenir d’un passage et établir le devis. Pour les particuliers, le crédit d’impôt divise la facture par deux."),
        ("Le crédit d’impôt s’applique-t-il à toutes vos prestations ?", "Il concerne le nettoyage de vitres au domicile des particuliers : avec l’avance immédiate de l’Urssaf, vous ne réglez que 50 %. La toiture, la façade et la terrasse n’y ouvrent pas droit."),
        ("Comment se passe un devis pour une toiture ou une façade ?", "Nous passons voir la toiture ou la façade, sans engagement : état des tuiles ou de l’enduit, surface, accès. Vous recevez ensuite un devis détaillé."),
        ("Dans quelles communes intervenez-vous ?", "Aix-en-Provence et le Pays d’Aix, Martigues, la Côte Bleue (Carry-le-Rouet, Sausset-les-Pins, Ensuès-la-Redonne), Châteauneuf-les-Martigues, Bouc-Bel-Air, Gardanne, et le Sud Luberon jusqu’à Pertuis et Cadenet."),
        ("Comment faites-vous pour les vitres en hauteur ?", "Nous utilisons une perche télescopique alimentée en eau pure, depuis le sol. Pour les Velux et les accès délicats, nous travaillons avec un harnais."),
        ("Travaillez-vous pour les entreprises ?", "Oui : commerces, bureaux, cabinets et artisans pour les fins de chantier. Passages planifiés chaque semaine, tous les quinze jours ou chaque mois, hors horaires d’ouverture si besoin."),
    ]
    body = f"""
<section class="hero"><div class="wrap hero-grid">
 <div>
  <span class="kicker">{I['spark']}Pays d’Aix · Côte Bleue · Sud Luberon</span><a class="m-rating" href="{GMB_URL}" target="_blank" rel="noopener">{G_LOGO}{stars()} {RATING} <span>· {REVIEW_COUNT} avis Google</span></a>
  <h1>Nettoyage de vitres, toitures et façades <em>autour d’<span class="nw">Aix-en-Provence</span></em></h1>
  <p class="lead">Fenêtres, toitures et façades, mais aussi vérandas, vitrines et terrasses, chez les particuliers comme chez les professionnels.</p>
  <div class="hero-cta"><a class="btn btn-primary" href="#devis">{I['doc']}Demander mon devis</a><a class="btn btn-ghost" href="tel:{PHONE_INTL}">{I['phone']}{PHONE}</a></div>
  {proof_list()}
 </div>
 <div class="hero-media">
  <div class="hero-photo">{img('fred-perche', 'Frédéric nettoie une baie vitrée à la perche', '(max-width:1080px) 100vw, 540px', eager=True)}</div>
  {float_rating()}
  <div class="float float-quote">« {E(q['t'][:118].rsplit(' ',1)[0])}… »<span>{stars()} {E(q['n'])}, avis Google</span></div>
 </div>
</div></section>
{ticker()}
<section class="sec" id="services"><div class="wrap">
 {sec_head('Prestations', 'Ce que nous nettoyons, <em>du sol au toit</em>', 'Six prestations, le même soin du détail. Cliquez pour voir ce qui est compris.')}
 <div class="bento">{bento}</div>
 <div class="more-svc"><span style="font-weight:600;color:var(--muted)">Aussi :</span>{more}</div>
</div></section>
{reviews_section(featured, more=rest)}
<section class="sec"><div class="wrap">
 {sec_head('Le résultat', 'Des surfaces nettes, <em>en images</em>', 'Photos prises par Frédéric sur ses chantiers.')}
 <div class="proofs">
  <figure class="photo-card rv">{img('avant-apres-vitre', 'Fenêtre à moitié nettoyée : avant et après', '(max-width:760px) 100vw, 50vw')}<figcaption>Vitre : avant / après</figcaption></figure>
  <figure class="photo-card rv">{img('terrasse-granito', 'Terrasse en granito, zone nettoyée et zone d’origine', '(max-width:760px) 100vw, 25vw')}<figcaption>Terrasse : zone nettoyée en bas</figcaption></figure>
  <figure class="photo-card rv">{img('veranda-toit-apres', 'Toit de véranda après nettoyage', '(max-width:760px) 100vw, 25vw')}<figcaption>Toit de véranda</figcaption></figure>
  <figure class="photo-card rv">{img('avant-apres-vitre2', 'Vitre avant et après nettoyage', '(max-width:760px) 100vw, 25vw')}<figcaption>Baie : avant / après</figcaption></figure>
  <figure class="photo-card rv">{img('garde-corps-mer', 'Garde-corps en verre face à la mer', '(max-width:760px) 100vw, 25vw')}<figcaption>Garde-corps, Côte Bleue</figcaption></figure>
 </div>
</div></section>
<section class="sec sec-alt"><div class="wrap">
 {sec_head('Méthode', 'Trois étapes, <em>pas de surprise</em>' if False else 'Comment ça se passe', '')}
 {steps()}
</div></section>
<section class="sec"><div class="wrap split">
 <div class="panel light rv"><h3>Particuliers</h3><p>Maison, appartement, villa : vitres, toiture, façade, véranda, volets roulants et terrasse.</p>
  <ul><li>{I['check']}Crédit d’impôt de 50 % sur le nettoyage de vitres</li><li>{I['check']}Avance immédiate : vous ne payez que votre part</li><li>{I['check']}Passage ponctuel ou régulier, selon votre exposition</li></ul>
  <div class="price-ex"><span>Prestation vitres facturée</span><s>100 €</s><span>vous réglez</span><b>50 €</b></div>
  <a class="btn btn-primary" href="{u('service/fenetres-chassis/')}">Nettoyage de vitres {I['arrow']}</a></div>
 <div class="panel dark rv"><h3>Professionnels</h3><p>Commerces, bureaux, cabinets, artisans du bâtiment.</p>
  <ul><li>{I['check']}Vitrines entretenues chaque semaine, quinzaine ou mois</li><li>{I['check']}Interventions avant l’ouverture ou après la fermeture</li><li>{I['check']}Nettoyage de fin de chantier avant remise des clés</li><li>{I['check']}Facture au nom de l’entreprise</li></ul>
  <a class="btn btn-white" href="{u('service/vitrines-de-commerce/')}">Vitrines et locaux pro {I['arrow']}</a></div>
</div></section>
<section class="sec sec-alt"><div class="wrap about">
 <div class="about-photos rv"><div class="p1">{img('fred-portrait', 'Frédéric Peres, artisan laveur de vitres', '(max-width:1080px) 100vw, 460px')}</div><div class="p2">{img('vitre-velux-toit', 'Velux nettoyé sur un toit en tuiles canal', '240px')}</div></div>
 <div class="rv">{eyebrow('Votre artisan')}<h2>Un seul interlocuteur, <em>du devis à la dernière vitre</em></h2>
  <p>Frédéric Peres, artisan inscrit au répertoire des métiers, réalise lui-même les interventions. Vous avez le même interlocuteur au téléphone, sur le devis et sur le chantier.</p>
  <ul class="checks">
   <li>{I['check']}<span><b>Ponctualité.</b> Les horaires convenus sont tenus, les avis le disent mieux que nous.</span></li>
   <li>{I['check']}<span><b>Contrôle avant de partir.</b> Si un résultat ne vous convient pas, nous repassons gratuitement.</span></li>
   <li>{I['check']}<span><b>Matériel professionnel.</b> Raclettes, mouilleurs, perche à eau pure, harnais pour les accès en hauteur.</span></li>
  </ul>
  <blockquote class="pull">« Frédéric est très consciencieux quant à la qualité de son travail. Le rendu du nettoyage des vitres est toujours impeccable. »<cite>Valérie B., avis Google</cite></blockquote>
  <a class="btn btn-ghost" href="{u('a-propos/')}">En savoir plus {I['arrow']}</a></div>
</div></section>
<section class="sec" id="zone"><div class="wrap zone">
 <div class="rv">{eyebrow('Zone d’intervention')}<h2>Du Pays d’Aix <em>à la Côte Bleue</em></h2>
  <p>Nous intervenons dans les Bouches-du-Rhône et le Sud Luberon. Voici nos principales communes :</p>
  <div class="city-grid">{cities}</div>
  <p class="note">Également : {E(others)}, et les communes voisines. Une autre commune ? Demandez-nous.</p></div>
 <div class="map rv">{map_svg()}</div>
</div></section>
{faq_block(faq)}
{quote_form('Accueil')}
"""
    schema = [org_schema(), faq_schema(faq), {"@context": "https://schema.org", "@type": "WebSite", "name": BRAND, "url": DOMAIN + "/"}]
    page('', 'Nettoyage de vitres, toiture et façade à Aix-en-Provence | Novéo Clean',
         f'Vitres et baies vitrées, toitures, façades, vérandas et vitrines autour d’Aix-en-Provence, Martigues et la Côte Bleue. {RATING}/5 sur {REVIEW_COUNT} avis Google. Devis gratuit sous 24 h.',
         body, schema=schema, current='home')

def build_service(s):
    common = ['Madjid', 'Christine P.', 'Nathalie E.', 'Marie-Annick L.', 'Angélique A.', 'Martine D.']
    revs = reviews_for(s['review_tags'], 6) if s['review_tags'] else [r for n in common for r in REVIEWS if r['n'] == n]
    rev_title = f'Ce qu’en disent <em>nos clients</em>' if s['review_tags'] else f'Ponctualité et soin, <em>notés {RATING}/5</em>'
    parts = []
    if s.get('signs'):
        parts.append(f'<section class="sec"><div class="wrap">{sec_head("Les signes", "Quand faut-il <em>nettoyer sa toiture</em> ?")}{tiles(s["signs"], four=True)}</div></section>')
    if s.get('includes'):
        parts.append(f'<section class="sec{" sec-alt" if s.get("signs") else ""}"><div class="wrap">{sec_head("Ce qui est compris", "Le détail <em>de la prestation</em>")}{tiles(s["includes"])}</div></section>')
    if s.get('steps_custom'):
        parts.append(f'<section class="sec sec-alt"><div class="wrap">{sec_head("Méthode", "Les étapes <em>du chantier</em>")}{steps(s["steps_custom"])}</div></section>')
    note = '<p class="note">Photos d’illustration.</p>' if s.get('stock_photos') else ''
    if s.get('pairs'):
        cards = ''
        for av, ap, cap in s['pairs']:
            cards += (f'<figure class="pair rv"><div class="pair-imgs">'
                      f'<div>{img(av, cap + " : avant", "(max-width:760px) 50vw, 300px")}<span class="lbl">Avant</span></div>'
                      f'<div>{img(ap, cap + " : après", "(max-width:760px) 50vw, 300px")}<span class="lbl ok">Après</span></div>'
                      f'</div><figcaption>{E(cap)}</figcaption></figure>')
        parts.append(f'<section class="sec"><div class="wrap">{sec_head("Avant / après", "Le résultat, <em>avant et après</em>", "Chaque paire montre la même surface, avant et après le chantier.")}<div class="pairs{" three" if len(s["pairs"]) == 3 else ""}">{cards}</div>{note}</div></section>')
    elif s.get('beforeafter'):
        a_, b_, alt = s['beforeafter']
        side = ''.join(f'<figure class="photo-card rv">{img(n, c, "(max-width:1080px) 100vw, 480px")}<figcaption>{E(c)}</figcaption></figure>' for n, c in s['gallery'][:2])
        parts.append(f'<section class="sec"><div class="wrap">{sec_head("Avant / après", "Glissez pour <em>comparer</em>")}<div class="ba-grid">{before_after(a_, b_, alt)}<div class="ba-side">{side}</div></div>{gallery(s["gallery"][2:], wide_first=False) if len(s["gallery"]) > 2 else ""}{note}</div></section>')
    else:
        head_ = sec_head("En images", "Le résultat <em>en images</em>") if s.get('stock_photos') else sec_head("En images", "Des chantiers <em>récents</em>", "Photos prises sur nos interventions.")
        parts.append(f'<section class="sec"><div class="wrap">{head_}{gallery(s["gallery"])}{note}</div></section>')
    if s.get('extra') == 'credit':
        parts.append(f"""<section class="sec-tight"><div class="wrap split">
 <div class="panel light rv"><h3>Crédit d’impôt : <em style="color:var(--azur)">50 %</em> de la facture</h3><p>Le nettoyage de vitres au domicile d’un particulier ouvre droit au crédit d’impôt des services à la personne. Avec l’avance immédiate de l’Urssaf, la réduction est appliquée dès le paiement.</p>
  <div class="price-ex"><span>Prestation facturée</span><s>100 €</s><span>vous réglez</span><b>50 €</b></div></div>
 <div class="panel dark rv"><h3>Eau pure, sans auréoles</h3><p>Pour les vitres en hauteur et les surfaces extérieures, nous utilisons une perche alimentée en eau pure : débarrassée de son calcaire, elle sèche sans laisser d’auréoles.</p>
  <ul><li>{I['check']}Baies et fenêtres d’étage depuis le sol</li><li>{I['check']}Séchage sans traces de calcaire</li><li>{I['check']}Utile en bord de mer contre le voile salé</li></ul></div>
</div></section>""")
    if s.get('sectors'):
        chips = ''.join(f'<span class="chip">{E(x)}</span>' for x in s['sectors'])
        parts.append(f'<section class="sec-tight"><div class="wrap">{sec_head("Secteurs", "Secteurs <em>où nous intervenons</em>")}<div class="sectors rv">{chips}</div></div></section>')
    if not s.get('steps_custom'):
        parts.append(f'<section class="sec sec-alt"><div class="wrap">{sec_head("Déroulé", "Comment ça se passe")}{steps()}</div></section>')
    parts.append(reviews_section(revs, rev_title, alt=False))
    parts.append(faq_block(s['faq']))
    parts.append(f'<section class="sec sec-alt"><div class="wrap">{sec_head("Autres prestations", "Nous nettoyons <em>aussi</em>")}{mini_services(s["key"])}</div></section>')
    parts.append(quote_form('Page ' + s['nav'], preset=s['form']))
    body = f"""
<section class="page-hero"><div class="wrap">
 {crumbs([("Prestations", "#services"), (s['nav'], s['url'])])}
 <div class="ph-grid">
  <div><span class="kicker">{I['spark']}{E(s['kicker'])}</span><a class="m-rating" href="{GMB_URL}" target="_blank" rel="noopener">{G_LOGO}{stars()} {RATING} <span>· {REVIEW_COUNT} avis Google</span></a><h1>{s['h1']}</h1><p class="lead">{E(s['lead'])}</p>
   <div class="hero-cta"><a class="btn btn-primary" href="#devis">{I['doc']}Devis gratuit</a><a class="btn btn-ghost" href="tel:{PHONE_INTL}">{I['phone']}{PHONE}</a></div>
   {proof_list([f'{RATING}/5 sur {REVIEW_COUNT} avis Google', 'Réponse sous 24 h', 'Visite gratuite' if s['key'] in ('toiture','facade') else ('Crédit d’impôt 50 %' if s['key'] == 'vitres' else ('Verre ou polycarbonate' if s['key'] == 'veranda' else 'Particuliers et professionnels'))])}</div>
  <div class="ph-photo">{img(s['hero'], s['hero_alt'], '(max-width:1080px) 100vw, 520px', eager=True)}{float_rating()}</div>
 </div>
</div></section>
{''.join(parts)}
"""
    schema = [org_schema(),
              {"@context": "https://schema.org", "@type": "Service", "name": re.sub('<[^>]+>', '', s['h1']), "serviceType": s['nav'],
               "provider": {"@id": DOMAIN + "/#entreprise"}, "areaServed": [{"@type": "City", "name": c} for c in ZONE_ALL], "url": absu(s['url'])},
              crumbs_schema([("Accueil", ""), (s['nav'], s['url'])]), faq_schema(s['faq'])]
    page(s['url'], s['title'], s['desc'], body, image=s['hero'], schema=schema)

def build_city(c):
    revs = [r for r in REVIEWS if c.get('review_place') and r.get('place') == c['review_place']]
    revs += [r for r in REVIEWS if r not in revs and len(r['t']) > 120][:6 - len(revs)]
    links = ''.join(f'<a class="city" href="{u(x + "/")}">{I["pin"]}{E(next(cc["name"] for cc in CITIES if cc["slug"] == x))}</a>' for x in c['links'])
    near = ''.join(f'<span class="chip">{E(x)}</span>' for x in c['near'])
    areas = ''.join(f'<span class="chip">{E(x)}</span>' for x in c['areas'])
    n = c['name']
    a_n = ('à ' + n) if not n.startswith('La ') else ('à ' + n)
    faq = [
        (f"Intervenez-vous à {n} ?", f"Oui, nous intervenons à {n} et dans les communes voisines. Le devis est gratuit."),
        ("Sous quel délai pouvez-vous passer ?", "Nous répondons sous 24 h. Le délai d’intervention dépend de la saison et de la tournée ; nous vous proposons une date dès le devis accepté."),
        ("Le crédit d’impôt s’applique-t-il ?", "Oui pour le nettoyage de vitres au domicile d’un particulier : avec l’avance immédiate, vous réglez 50 % de la facture."),
        (f"Quelles autres prestations proposez-vous {a_n} ?", "Vérandas, vitrines et locaux professionnels, terrasses et garde-corps, toitures et façades, nettoyage de fin de chantier."),
    ]
    body = f"""
<section class="page-hero"><div class="wrap">
 {crumbs([("Zones", "#zone"), (n, c['slug'] + '/')])}
 <div class="ph-grid">
  <div><span class="kicker">{I['pin']}Laveur de vitres · {E(c['cp'])}</span><a class="m-rating" href="{GMB_URL}" target="_blank" rel="noopener">{G_LOGO}{stars()} {RATING} <span>· {REVIEW_COUNT} avis Google</span></a><h1>Nettoyage de vitres <em>{E(a_n)}</em></h1><p class="lead">{E(c['intro'])}</p>
   <div class="hero-cta"><a class="btn btn-primary" href="#devis">{I['doc']}Devis gratuit</a><a class="btn btn-ghost" href="tel:{PHONE_INTL}">{I['phone']}{PHONE}</a></div>
   {proof_list()}</div>
  <div class="ph-photo">{img(c['photo'], c['photo_alt'], '(max-width:1080px) 100vw, 520px', eager=True)}{float_rating()}</div>
 </div>
</div></section>
<section class="sec"><div class="wrap">{sec_head(n, f'Ce qui compte <em>{E(a_n)}</em>')}{tiles(c['local'])}</div></section>
<section class="sec sec-alt"><div class="wrap">{sec_head('Prestations', f'Ce que nous nettoyons <em>{E(a_n)}</em>')}{mini_services()}</div></section>
{reviews_section(revs, f'Ils nous ont fait <em>confiance</em>', alt=False)}
<section class="sec sec-alt"><div class="wrap zone">
 <div class="rv">{eyebrow('Secteur')}<h2>{E(n)} <em>et alentours</em></h2>
  {f'<p>Dans tous les quartiers, par exemple :</p><div class="sectors" style="margin-bottom:18px">{areas}</div>' if areas else ''}
  <p>Communes voisines :</p><div class="sectors" style="margin-bottom:22px">{near}</div>
  <p>Autres pages de la zone :</p><div class="city-grid">{links}</div></div>
 <div class="map rv">{map_svg()}</div>
</div></section>
{faq_block(faq)}
{quote_form('Page ville ' + n, preset='vitres', commune=n)}
"""
    schema = [org_schema(), crumbs_schema([("Accueil", ""), (f"Nettoyage de vitres {a_n}", c['slug'] + '/')]), faq_schema(faq)]
    page(c['slug'] + '/', f'Nettoyage de vitres {a_n} | Laveur de vitres · Novéo Clean',
         f'Laveur de vitres {a_n} ({c["cp"]}) : vitres, baies vitrées, vérandas, vitrines. {RATING}/5 sur {REVIEW_COUNT} avis Google, crédit d’impôt 50 %, devis gratuit sous 24 h.',
         body, image=c['photo'], schema=schema)

def build_realisations():
    groups = [
        ('Vitres et baies vitrées', [('fred-perche','Baie vitrée à la perche'),('baie-platanes','Verrière d’angle'),('vitre-mousse','Mouillage avant raclage'),('rail-baie','Rail de baie coulissante'),('baie-maison','Baie de maison'),('fenetres-loft','Fenêtres d’atelier'),('vitre-velux-toit','Velux sur tuiles canal'),('baies-pelissanne','Baies vitrées, Pélissanne')]),
        ('Vérandas', [('veranda-jacuzzi','Véranda avec spa, Carry-le-Rouet'),('veranda-fuveau','Véranda, Fuveau'),('veranda-toit','Toit de véranda'),('veranda-salle','Véranda salle à manger'),('veranda-restaurant','Véranda de restaurant'),('veranda-jardin','Véranda sur jardin'),('veranda-toit-apres','Toit de véranda après nettoyage'),('verriere-atelier','Verrière d’atelier')]),
        ('Commerces et locaux', [('vitrine-pertuis','Restaurant, Pertuis'),('vitrine-supermarche','Supermarché, Gardanne'),('vitrine-velo','Magasin de vélos'),('vitrine-montres','Horlogerie'),('local-fin-chantier','Fin de chantier, local pro'),('cabinet-vert','Cabinet'),('vitrine-cafe','Café-restaurant'),('local-pro','Local d’activité')]),
        ('Garde-corps et terrasses', [('garde-corps-mer','Garde-corps vue mer'),('garde-corps-aix','Garde-corps de piscine, Aix-en-Provence'),('garde-corps-piscine','Garde-corps de piscine'),('terrasse-granito','Terrasse en granito'),('terrasse-escalier','Terrasse et garde-corps à câbles'),('terrasse-machine','Dalle nettoyée à la machine'),('garde-corps-piscine2','Piscine et garde-corps'),('velux-tuiles','Velux sur tuiles canal')]),
    ]
    secs = ''
    for k, (t, items) in enumerate(groups):
        secs += f'<section class="sec-tight{" sec-alt" if k % 2 else ""}"><div class="wrap"><h2 class="rv">{E(t)}</h2>{gallery(items, wide_first=False)}</div></section>'
    body = f"""
<section class="page-hero"><div class="wrap">{crumbs([("Réalisations", "nos-realisations/")])}
 <div style="max-width:760px"><span class="kicker">{I['spark']}Bouches-du-Rhône et Sud Luberon</span><h1>Nos réalisations <em>en images</em></h1>
 <p class="lead">Des photos prises sur nos chantiers : vitres de maisons et d’appartements, vérandas, vitrines de commerces, garde-corps et terrasses.</p></div></div></section>
{secs}
{cta_band()}
{quote_form('Réalisations')}
"""
    page('nos-realisations/', 'Nos réalisations : vitres, vérandas, vitrines | Novéo Clean Services',
         'Photos de nos chantiers de nettoyage de vitres, vérandas, vitrines, garde-corps et terrasses à Aix-en-Provence, sur la Côte Bleue et dans le Sud Luberon.',
         body, image='veranda-jacuzzi', schema=[org_schema(), crumbs_schema([("Accueil", ""), ("Réalisations", "nos-realisations/")])])

def build_about():
    body = f"""
<section class="page-hero"><div class="wrap">{crumbs([("À propos", "a-propos/")])}
 <div class="about">
  <div class="about-photos rv"><div class="p1">{img('fred-portrait', 'Frédéric Peres', '(max-width:1080px) 100vw, 460px', eager=True)}</div><div class="p2">{img('fred-raclette', 'Finition d’une baie vitrée', '240px')}</div></div>
  <div><span class="kicker">{I['user']}L’artisan derrière Novéo</span><h1>Frédéric Peres, <em>artisan laveur de vitres</em></h1>
   <p class="lead">Inscrit au répertoire des métiers, Frédéric réalise lui-même chaque intervention, chez les particuliers comme chez les professionnels, du Pays d’Aix à la Côte Bleue et au Sud Luberon.</p>
   <p>Vitres et baies vitrées, toitures, façades, vérandas, vitrines et terrasses : chaque surface est traitée avec la méthode et le matériel qui lui conviennent.</p>
   <div class="hero-cta"><a class="btn btn-primary" href="#devis">{I['doc']}Demander un devis</a><a class="btn btn-ghost" href="tel:{PHONE_INTL}">{I['phone']}{PHONE}</a></div></div>
 </div></div></section>
<section class="sec sec-alt"><div class="wrap">{sec_head('Engagements', 'Ce sur quoi <em>vous pouvez compter</em>')}
{tiles([('Ponctualité', 'Les horaires convenus sont respectés, et vous êtes prévenu en cas d’imprévu.'),('Contrôle qualité', 'Chaque intervention se termine par une vérification. Si le résultat ne vous convient pas, nous repassons gratuitement.'),('Réponse sous 24 h', 'Un devis détaillé et gratuit, établi après une visite ou, pour un petit chantier, sur photos.'),('Un seul interlocuteur', 'La même personne au téléphone, sur le devis et sur le chantier.'),('Connaissance du terrain', 'Mistral, embruns, pins, calcaire : les produits et la méthode s’adaptent à chaque situation.'),('Crédit d’impôt', 'Facturation via l’avance immédiate de l’Urssaf pour le nettoyage de vitres des particuliers.')])}
</div></section>
{reviews_section([r for r in REVIEWS if 'Frédéric' in r['t'] and len(r['t']) > 80][:6], 'Ce que les clients <em>disent de Frédéric</em>', alt=False)}
{cta_band()}
{quote_form('À propos')}
"""
    page('a-propos/', 'À propos : Frédéric Peres, artisan laveur de vitres | Novéo Clean',
         'Frédéric Peres, artisan laveur de vitres inscrit au répertoire des métiers, intervient lui-même autour d’Aix-en-Provence, sur la Côte Bleue et dans le Sud Luberon.',
         body, image='fred-portrait', schema=[org_schema(), crumbs_schema([("Accueil", ""), ("À propos", "a-propos/")])])

def build_contact():
    body = f"""
<section class="page-hero"><div class="wrap">{crumbs([("Contact", "contact-entreprise-de-nettoyage-aix-en-provence/")])}
 <div class="ph-grid contact-grid">
  <div><span class="kicker">{I['phone']}Réponse sous 24 h</span><h1>Contacter <em>Novéo Clean Services</em></h1>
   <p class="lead">Un devis, une question, un conseil ? Frédéric vous répond directement, par téléphone, SMS, WhatsApp ou e-mail.</p>
   <div class="tiles contact-tiles">
    <a class="tile" href="tel:{PHONE_INTL}"><span class="ic">{I['phone']}</span><h2 class="h3">{PHONE}</h2><p>Appel ou SMS, du lundi au dimanche.</p></a>
    <a class="tile" href="{WHATSAPP}" target="_blank" rel="noopener"><span class="ic">{I['wa']}</span><h2 class="h3">WhatsApp</h2><p>Pratique pour envoyer des photos.</p></a>
    <a class="tile" href="mailto:{EMAIL}"><span class="ic">{I['mail']}</span><h2 class="h3">E-mail</h2><p>{EMAIL}</p></a>
    <div class="tile"><span class="ic">{I['clock']}</span><h2 class="h3">Horaires</h2><p>Téléphone : lun.–sam. 6 h–23 h, dim. 8 h–20 h. {HOURS_WORK}.</p></div>
   </div></div>
  {quote_form('Contact', bare=True)}
 </div>
</div></section>
"""
    page('contact-entreprise-de-nettoyage-aix-en-provence/', 'Contact et devis gratuit | Novéo Clean Services, Aix-en-Provence',
         f'Contactez Novéo Clean Services : {PHONE} (appel, SMS, WhatsApp) ou formulaire de devis. Réponse sous 24 h, du Pays d’Aix à la Côte Bleue.',
         body, schema=[org_schema(), {"@context": "https://schema.org", "@type": "ContactPage", "url": absu('contact-entreprise-de-nettoyage-aix-en-provence/')}])

def fix_links(c):
    rep = {'/contact/': '/contact-entreprise-de-nettoyage-aix-en-provence/', '/contact': '/contact-entreprise-de-nettoyage-aix-en-provence/'}
    def sub(m):
        p = m.group(1) or '/'
        if p.startswith('/project/'): p = '/nos-realisations/'
        p = rep.get(p, p)
        return 'href="' + u(p) + '"'
    return re.sub(r'href="https?://noveoclean\.fr(/[^"]*)?"', sub, c)

def build_blog():
    cards = ''
    for p in POSTS:
        txt = open(os.path.join(ROOT, 'src/posts', p['wp_slug'] + '.html')).read()
        intro = re.sub('<[^>]+>', ' ', txt); intro = re.sub(r'\s+', ' ', intro).strip()[:150].rsplit(' ', 1)[0] + '…'
        date_fr = datetime.date.fromisoformat(p['date']).strftime('%d/%m/%Y')
        cards += f'<a class="card rv" href="{u(p["url"])}"><div class="cimg">{img(p["img"], "", "(max-width:760px) 100vw, 33vw")}</div><div class="cbody"><small style="color:var(--muted)">{date_fr}</small><h3>{E(p["title"])}</h3><p>{E(intro)}</p></div></a>'
        body = f"""
<section class="page-hero"><div class="wrap">{crumbs([("Conseils", "blog/"), (p['title'][:40] + '…', p['url'])])}
 <div class="post-hero"><span class="kicker">{I['spark']}Conseil</span><h1>{E(p['title'])}</h1><p class="meta">Publié le {date_fr} · {BRAND}</p></div>
 <div class="post-cover">{img(p['img'], p['title'], '(max-width:1000px) 100vw, 1000px', eager=True)}</div>
</div></section>
<section class="sec-tight"><div class="wrap prose">{fix_links(txt)}</div></section>
{cta_band()}
<section class="sec sec-alt"><div class="wrap">{sec_head("Prestations", "Nos <em>prestations</em>")}{mini_services()}</div></section>
{quote_form('Article ' + p['wp_slug'])}
"""
        art = {"@context": "https://schema.org", "@type": "BlogPosting", "headline": p['title'], "datePublished": p['date'], "dateModified": p['date'],
               "image": img_url(p['img']), "author": {"@type": "Person", "name": OWNER}, "publisher": {"@id": DOMAIN + "/#entreprise"}, "mainEntityOfPage": absu(p['url'])}
        page(p['url'], p['title'] + ' | Novéo Clean', intro[:155], body, image=p['img'], schema=[org_schema(), art, crumbs_schema([("Accueil", ""), ("Conseils", "blog/"), (p['title'], p['url'])])])
    body = f"""
<section class="page-hero"><div class="wrap">{crumbs([("Conseils", "blog/")])}
 <div style="max-width:760px"><span class="kicker">{I['spark']}Blog</span><h1>Conseils <em>d’entretien</em></h1><p class="lead">Vitres, vérandas, vitrines : nos conseils pour garder des surfaces nettes entre deux passages.</p></div></div></section>
<section class="sec-tight"><div class="wrap cards3">{cards}</div></section>
{quote_form('Blog')}
"""
    page('blog/', 'Conseils d’entretien des vitres et vérandas | Novéo Clean Services', 'Conseils pour entretenir vitres, vérandas et vitrines en Provence : fréquence, méthode, vitres en hauteur, préparation des fêtes.', body)

def build_legal():
    lines = [BRAND, f"{OWNER}, {LEGAL_FORM.lower()}", f"SIRET : {SIRET}"]
    if RNE: lines.append(f"Immatriculation : {RNE}")
    if TVA: lines.append(TVA)
    lines += [f"Activité (NAF) : {NAF}", f"Siège : {SIEGE}", f"Téléphone : {PHONE}", f'E-mail : <a href="mailto:{EMAIL}">{EMAIL}</a>']
    med = f"<h2>Médiation de la consommation</h2><p>En cas de litige, le client consommateur peut recourir gratuitement au médiateur de la consommation : {MEDIATEUR}.</p>" if MEDIATEUR else ''
    body = f"""
<section class="page-hero"><div class="wrap legal">{crumbs([("Mentions légales", "mentions-legales/")])}<h1>Mentions <em>légales</em></h1></div></section>
<section class="sec-tight"><div class="wrap legal">
<h2>Éditeur du site</h2>
<p>{'<br>'.join(lines)}</p>
<p>Directeur de la publication : {OWNER}.</p>
<h2>Hébergement</h2><p>LWS (Ligne Web Services), 10 rue Penthièvre, 75008 Paris – <a href="https://www.lws.fr" rel="noopener">lws.fr</a></p>
<h2>Propriété intellectuelle</h2><p>Les textes, photos et éléments graphiques de ce site sont la propriété de {BRAND} ou utilisés avec autorisation. Toute reproduction sans accord préalable est interdite.</p>
<h2>Avis clients</h2><p>Les avis affichés proviennent de la fiche Google de l’entreprise. L’orthographe a été corrigée et les noms sont abrégés.</p>
{med}
</div></section>"""
    page('mentions-legales/', 'Mentions légales | Novéo Clean Services', 'Mentions légales du site Novéo Clean Services : éditeur, hébergeur, propriété intellectuelle.', body)
    body = f"""
<section class="page-hero"><div class="wrap legal">{crumbs([("Confidentialité", "confidentialite/")])}<h1>Politique de <em>confidentialité</em></h1></div></section>
<section class="sec-tight"><div class="wrap legal">
<h2>Responsable du traitement</h2><p>{OWNER}, {BRAND}, SIRET {SIRET}. Contact : <a href="mailto:{EMAIL}">{EMAIL}</a>.</p>
<h2>Données collectées et finalité</h2><p>Lorsque vous remplissez le formulaire de devis : nom, téléphone, e-mail (facultatif), commune et code postal, description du besoin et photos éventuelles. Ces données servent uniquement à répondre à votre demande et à établir un devis. L’adresse IP de l’envoi est enregistrée avec la demande, pour lutter contre les envois abusifs.</p>
<h2>Base légale</h2><p>Le traitement repose sur votre demande : il est nécessaire aux mesures précontractuelles (réponse et devis) que vous sollicitez.</p>
<h2>Durée de conservation</h2><p>Les demandes sans suite, photos comprises, sont supprimées au plus tard trois ans après le dernier contact. Les données des clients sont conservées le temps nécessaire à la relation commerciale et aux obligations comptables.</p>
<h2>Destinataires</h2><p>Les données ne sont ni vendues ni cédées. Elles sont traitées par {BRAND} et par ses prestataires techniques (hébergement, messagerie) pour le seul fonctionnement du service.</p>
<h2>Cookies et mesure d’audience</h2><p>Le site ne dépose aujourd’hui aucun cookie de mesure d’audience ou de publicité. Si de tels outils sont ajoutés (par exemple Google Analytics ou Google Ads), votre consentement sera demandé au préalable par un bandeau, et cette page sera mise à jour, y compris sur les éventuels transferts de données hors de l’Union européenne.</p>
<h2>Vos droits</h2><p>Vous pouvez accéder à vos données, les rectifier, les supprimer ou vous opposer à leur traitement en écrivant à <a href="mailto:{EMAIL}">{EMAIL}</a>. Vous pouvez aussi saisir la CNIL (cnil.fr).</p>
</div></section>"""
    page('confidentialite/', 'Politique de confidentialité | Novéo Clean Services', 'Comment Novéo Clean Services traite les données transmises par le formulaire de devis.', body)
    body = f"""
<section class="page-hero"><div class="wrap" style="text-align:center;max-width:720px">
 <span class="kicker">{I['check']}Demande envoyée</span><h1>Merci, <em>c’est bien reçu</em></h1>
 <p class="lead" style="margin-inline:auto">Nous revenons vers vous sous 24 h. Pour une demande urgente, appelez ou écrivez sur WhatsApp.</p>
 <div class="hero-cta" style="justify-content:center"><a class="btn btn-primary" href="tel:{PHONE_INTL}">{I['phone']}{PHONE}</a><a class="btn btn-wa" href="{WHATSAPP}" target="_blank" rel="noopener">{I['wa']}WhatsApp</a></div>
 <p><a href="{u()}">Retour à l’accueil</a></p>
</div></section>
{reviews_section([r for r in REVIEWS if len(r['t']) > 150][:4], alt=True)}"""
    page('merci/', 'Merci pour votre demande | Novéo Clean Services', 'Votre demande de devis a bien été envoyée.', body)
    body = f"""<section class="page-hero"><div class="wrap" style="text-align:center;max-width:720px"><span class="kicker">Erreur 404</span><h1>Cette page <em>n’existe plus</em></h1>
<p class="lead" style="margin-inline:auto">Le site a fait peau neuve. Retrouvez nos prestations ci-dessous.</p><div class="hero-cta" style="justify-content:center"><a class="btn btn-primary" href="{u()}">Accueil</a><a class="btn btn-ghost" href="#devis">Devis gratuit</a></div></div></section>
<section class="sec-tight"><div class="wrap">{mini_services()}</div></section>{quote_form('Page 404')}"""
    page('404.html', 'Page introuvable | Novéo Clean Services', 'Page introuvable.', body)
    PAGES.pop()  # 404 hors sitemap

# ---------------------------------------------------------------- fichiers techniques
REDIRECTS = [
    ('laveur-de-vitres-aix-en-provence/', 'nettoyage-de-vitres-aix-en-provence/'),
    ('laveur-de-vitres-pertuis/', 'nettoyage-de-vitres-pertuis/'),
    ('service/fenetres-de-toit/', 'service/fenetres-chassis/'),
    ('service/verrieres/', 'service/fenetres-chassis/'),
    ('service/garde-corps/', 'service/terrasses/'),
    ('service_cat/particuliers/', ''),
    ('service_cat/professionnels/', 'service/vitrines-de-commerce/'),
    ('services/', '#services'),
    ('contact/', 'contact-entreprise-de-nettoyage-aix-en-provence/'),
    ('testimonial/', ''),
    ('2025/09/27/elementor-1659/', 'service/fenetres-chassis/'),
    ('2025/09/27/vitrine-de-commerce-limportance-du-premier-regard/', 'service/vitrines-de-commerce/'),
    ('2025/09/27/fin-de-chantier-les-etapes-dun-nettoyage-reussi/', 'service/nettoyage-fin-de-chantier/'),
]

def build_tech():
    # .htaccess (Apache/LiteSpeed : LWS, o2switch, Hostinger)
    rules = '\n'.join(f'RedirectMatch 301 ^/{re.escape(a.rstrip("/"))}/?$ /{b}' for a, b in REDIRECTS)
    ht = f"""# Novéo Clean Services
Options -Indexes
DirectoryIndex index.html
ErrorDocument 404 /404.html
RewriteEngine On
RewriteCond %{{HTTPS}} off
RewriteCond %{{HTTP:X-Forwarded-Proto}} !https
RewriteRule ^ https://%{{HTTP_HOST}}%{{REQUEST_URI}} [L,R=301]
RewriteCond %{{HTTP_HOST}} ^www\\.(.+)$ [NC]
RewriteRule ^ https://%1%{{REQUEST_URI}} [L,R=301]
# Anciennes adresses WordPress
{rules}
RedirectMatch 301 ^/project/.*$ /nos-realisations/
RedirectMatch 301 ^/service_cat/.*$ /
RedirectMatch 301 ^/(feed|comments/feed|wp-json|xmlrpc\\.php|author/.*|category/.*|tag/.*)/?$ /
RedirectMatch 410 ^/wp-content/uploads/woocommerce-placeholder.*$
<IfModule mod_headers.c>
 Header set X-Content-Type-Options "nosniff"
 Header set Referrer-Policy "strict-origin-when-cross-origin"
 <FilesMatch "\\.(webp|png|jpg|svg|woff2|ico)$">Header set Cache-Control "public, max-age=31536000, immutable"</FilesMatch>
 <FilesMatch "\\.(css|js)$">Header set Cache-Control "public, max-age=2592000"</FilesMatch>
 <FilesMatch "\\.html$">Header set Cache-Control "no-cache"</FilesMatch>
</IfModule>
<IfModule mod_deflate.c>AddOutputFilterByType DEFLATE text/html text/css application/javascript image/svg+xml application/json</IfModule>
"""
    open(os.path.join(OUT, '.htaccess'), 'w').write(ht)
    if PREVIEW:
        open(os.path.join(OUT, 'robots.txt'), 'w').write('User-agent: *\nDisallow: /\n')
        # Redirections côté client pour l'aperçu (GitHub Pages ne lit pas .htaccess)
        for a, b in REDIRECTS:
            if b.startswith('#'): b = '' + b
            d = os.path.join(OUT, a); os.makedirs(d, exist_ok=True)
            open(os.path.join(d, 'index.html'), 'w').write(f'<!DOCTYPE html><meta charset="utf-8"><meta name="robots" content="noindex"><link rel="canonical" href="{absu(b)}"><meta http-equiv="refresh" content="0;url={u(b)}"><a href="{u(b)}">Page déplacée</a>')
        open(os.path.join(OUT, '.nojekyll'), 'w').write('')
    else:
        open(os.path.join(OUT, 'robots.txt'), 'w').write(f'User-agent: *\nAllow: /\nDisallow: /contact.php\n\nSitemap: {DOMAIN}/sitemap.xml\n')
    sm = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
    for p, lm in PAGES:
        if p == 'merci/': continue
        sm += f'  <url><loc>{absu(p)}</loc><lastmod>{lm}</lastmod></url>\n'
    sm += '</urlset>\n'
    open(os.path.join(OUT, 'sitemap.xml'), 'w').write(sm)
    shutil.copy(os.path.join(ROOT, 'src/contact.php'), os.path.join(OUT, 'contact.php'))
    shutil.copy(os.path.join(ROOT, 'favicon.ico'), os.path.join(OUT, 'favicon.ico'))

def copy_assets():
    if os.path.exists(OUT):
        for n in os.listdir(OUT):
            if n in ('.git', 'CNAME'): continue
            p = os.path.join(OUT, n)
            shutil.rmtree(p) if os.path.isdir(p) else os.remove(p)
    os.makedirs(os.path.join(OUT, 'assets/css'), exist_ok=True)
    os.makedirs(os.path.join(OUT, 'assets/js'), exist_ok=True)
    shutil.copytree(os.path.join(ROOT, 'assets/img'), os.path.join(OUT, 'assets/img'), ignore=shutil.ignore_patterns('sizes.json'))
    shutil.copytree(os.path.join(ROOT, 'assets/fonts'), os.path.join(OUT, 'assets/fonts'))
    css = open(os.path.join(ROOT, 'src/site.css')).read()
    css = re.sub(r'/\*.*?\*/', '', css, flags=re.S); css = re.sub(r'\s*\n\s*', '\n', css)
    open(os.path.join(OUT, 'assets/css/site.css'), 'w').write(css)
    shutil.copy(os.path.join(ROOT, 'src/site.js'), os.path.join(OUT, 'assets/js/site.js'))

if __name__ == '__main__':
    copy_assets()
    build_home()
    for s in ALL_SERVICES: build_service(s)
    for c in CITIES: build_city(c)
    build_realisations(); build_about(); build_contact(); build_blog(); build_legal()
    build_tech()
    print(f'{len(PAGES)} pages -> {OUT} (base {BASE})')
