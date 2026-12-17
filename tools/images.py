"""Prépare les images du site (WebP, plusieurs largeurs) depuis les sources téléchargées.
Usage : python3 tools/images.py <dossier_sources>
Sources : site actuel noveoclean.fr (img/), fiche Google de Frédéric (gmb/), photothèque Cleanibat/Refreshome (cb/).
"""
import sys, os, json
from PIL import Image, ImageOps
SRC = sys.argv[1]
OUT = os.path.join(os.path.dirname(__file__), '..', 'assets', 'img')
os.makedirs(OUT, exist_ok=True)
WIDTHS = [480, 960, 1600]
# nom final : (fichier source, recadrage (x0,y0,x1,y1) en fraction ou None)
MAP = {
  # Frédéric et vitres (photos réelles de Frédéric)
  'fred-perche':        ('img/a-propos-scaled.jpg', (0, 0, 1, .5)),
  'fred-raclette':      ('img/a-propos-scaled.jpg', (0, .5, 1, 1)),
  'fred-portrait':      ('img/fred1.jpg', None),
  'vitre-mousse':       ('gmb/g37.jpg', None),
  'vitre-velux-toit':   ('gmb/g30.jpg', None),
  'velux-tuiles':       ('gmb/g64.jpg', None),
  'baie-platanes':      ('gmb/g26.jpg', None),
  'baie-maison':        ('gmb/g41.jpg', None),
  'baie-reflet':        ('gmb/g40.jpg', None),
  'fenetre-rideaux':    ('gmb/g36.jpg', None),
  'porte-fenetre':      ('gmb/g39.jpg', None),
  'baie-coulissante':   ('gmb/g22.jpg', None),
  'baie-terrasse-bois': ('img/IMG-20250923-WA0010.webp', None),
  'baie-etage':         ('gmb/g14.jpg', None),
  'fenetres-loft':      ('gmb/g44.jpg', None),
  'fenetre-provence':   ('gmb/g17.jpg', None),
  'rail-baie':          ('gmb/g27.jpg', None),
  'mouilleur':          ('gmb/g48.jpg', None),
  'baie-vue-ville':     ('gmb/g87.jpg', None),
  'fenetre-bandeau':    ('img/IMG-20250923-WA0033.jpg', None),
  'avant-apres-vitre':  ('gmb/g74.jpg', None),
  'avant-apres-vitre2': ('gmb/g76.jpg', None),
  'vitrine-pertuis':    ('img/IMG-20250923-WA0018-Copie.webp', None),
  'baies-pelissanne':   ('img/pelissane.jpg', None),
  'garde-corps-aix':    ('img/IMG-20250923-WA0007.webp', None),
  'facade-enduit-rose': ('gmb/g53.jpg', None),
  'facade-beige':       ('gmb/g68.jpg', None),
  'facade-pierre':      ('gmb/g18.jpg', None),
  # Vérandas
  'veranda-jacuzzi':    ('img/veranda-projet.jpg', None),
  'veranda-salle':      ('gmb/g08.jpg', None),
  'veranda-jardin':     ('gmb/g13.jpg', None),
  'veranda-restaurant': ('gmb/g19.jpg', None),
  'veranda-toit':       ('gmb/g69.jpg', None),
  'veranda-toit-apres': ('gmb/g12.jpg', None),
  'veranda-fuveau':     ('img/fuveau.jpg', None),
  'veranda-blanche':    ('gmb/g84.jpg', None),
  'veranda-alu':        ('gmb/g60.jpg', None),
  'verriere-atelier':   ('gmb/g01.jpg', None),
  # Pros
  'vitrine-velo':       ('gmb/g04.jpg', None),
  'vitrine-montres':    ('gmb/g28.jpg', None),
  'vitrine-supermarche':('img/gardanne.jpg', None),
  'vitrine-boutique':   ('gmb/g49.jpg', None),
  'local-pro':          ('gmb/g29.jpg', None),
  'local-fin-chantier': ('gmb/g07.jpg', None),
  'local-fin-chantier2':('gmb/g25.jpg', None),
  'vitrine-cafe':       ('gmb/g55.jpg', None),
  'vitrine-velo2':      ('gmb/g56.jpg', None),
  'cabinet-vert':       ('gmb/g31.jpg', None),
  # Garde-corps / terrasses (Frédéric)
  'garde-corps-mer':    ('gmb/g51.jpg', None),
  'garde-corps-piscine':('gmb/g05.jpg', None),
  'garde-corps-piscine2':('img/IMG-20250923-WA0014.jpg', None),
  'terrasse-escalier':  ('gmb/g16.jpg', None),
  'terrasse-granito':   ('gmb/g59.jpg', None),
  'terrasse-machine':   ('gmb/g15.jpg', None),
  # Toiture / façade / terrasse (photothèque Cleanibat et Refreshome, faute de photos de Frédéric)
  'toiture-avant':      ('cb/hydrofuge-incolore-1-avant.webp', None),
  'toiture-apres':      ('cb/hydrofuge-incolore-1-apres.webp', None),
  'toiture-avant2':     ('cb/marcq-en-baroeul-toiture-2-avant.webp', None),
  'toiture-apres2':     ('cb/marcq-en-baroeul-toiture-2-apres.webp', None),
  'toiture-nettoyage':  ('cb/rh_Nettoyage-de-toit-Refreshome.webp', None),
  'toiture-tuiles-rouges':('cb/toit-rouge-1-apres.webp', None),
  'toiture-traitement': ('cb/halluin-toiture-pendant.webp', None),
  'facade-avant':       ('cb/villeneuve-d-ascq-facade-2-avant.webp', None),
  'facade-apres':       ('cb/villeneuve-d-ascq-facade-2-apres.webp', None),
  'facade-claire':      ('cb/facade-1-apres.webp', None),
  'facade-avant2':      ('cb/villeneuve-d-ascq-facade-avant.webp', None),
  'facade-apres2':      ('cb/villeneuve-d-ascq-facade-apres.webp', None),
  'terrasse-bois-avant':('cb/terrasse-2-avant.webp', None),
  'terrasse-bois-apres':('cb/terrasse-2-apres.webp', None),
  'allee-avant':        ('cb/allee-1-avant.webp', None),
  'allee-apres':        ('cb/allee-1-apres.webp', None),
  # Photothèque Cleanibat (export Photos) : toiture et façade
  'toit-action':        ('cb2/t-action.jpg', None),
  'toit-avant1':        ('cb2/t-avant1.jpg', None),
  'toit-apres1':        ('cb2/t-apres1.jpg', None),
  'toit-avant2':        ('cb2/t-avant2.jpg', None),
  'toit-apres2':        ('cb2/t-apres2.jpg', None),
  'toit-soleil':        ('cb2/t-soleil.jpg', None),
  'toit-olivier':       ('cb2/t-olivier.jpg', None),
  'toit-mousse':        ('cb2/t-mousse.jpg', None),
  'toit-orange':        ('cb2/t-orange.jpg', None),
  'toit-echafaudage':   ('cb2/t-echafaudage.jpg', None),
  'facade-action':      ('cb2/f-action.jpg', None),
  'facade-propre':      ('cb2/f-propre.jpg', None),
  'facade-propre2':     ('cb2/f-propre2.jpg', None),
  'facade-coulures':    ('cb2/f-coulures.jpg', None),
  'facade-pro':         ('cb2/f-pro.jpg', None),
  'facade-bardage':     ('cb2/f-bardage.jpg', None),
  'toit-henin-avant':   ('cb2/t-henin-avant.webp', None),
  'toit-henin-apres':   ('cb2/t-henin-apres.webp', None),
  'toit-marcq-avant':   ('cb2/t-marcq-avant.webp', None),
  'toit-marcq-apres':   ('cb2/t-marcq-apres.webp', None),
  'toit-garage-avant':  ('cb2/t-garage-avant.jpg', None),
  'toit-garage-apres':  ('cb2/t-garage-apres.jpg', None),
  'toit-haie-avant':    ('cb2/t-haie-avant.jpg', None),
  'toit-haie-apres':    ('cb2/t-haie-apres.jpg', None),
  'terrasse-lille-avant': ('cb2/tr-lille-avant.webp', None),
  'terrasse-lille-apres': ('cb2/tr-lille-apres.webp', (0, 0, .76, .78)),
  'toit-hydro-avant':   ('cb2/t-hydro-avant.webp', None),
  'toit-hydro-apres':   ('cb2/t-hydro-apres.webp', None),
  'terrasse-croix-avant': ('cb2/tr-croix-avant.webp', None),
  'terrasse-croix-apres': ('cb2/tr-croix-apres.webp', None),
  'facade-pro-avant':   ('cb2/f-unilabs-avant.jpg', None),
  'terrasse-bois-machine': ('cb2/tr-bois-machine.jpg', None),
  'terrasse-bois-huilee':  ('cb2/tr-bois-huilee.jpg', None),
  'terrasse-paves-avant':  ('cb2/tr-paves-avant.jpg', None),
  'terrasse-paves-apres':  ('cb2/tr-paves-apres.jpg', None),
  'terrasse-ardoise':      ('cb2/tr-ardoise.jpg', None),
  'terrasse-ardoise2':     ('cb2/tr-ardoise2.jpg', None),
}
import glob
def find(rel):
    p = os.path.join(SRC, rel)
    if os.path.exists(p): return p
    hits = glob.glob(os.path.join(SRC, os.path.dirname(rel), os.path.basename(rel).split('.')[0] + '*'))
    if hits: return hits[0]
    raise FileNotFoundError(rel)
meta = {}
for name, (rel, crop) in MAP.items():
    im = Image.open(find(rel)); im = ImageOps.exif_transpose(im).convert('RGB')
    if crop:
        w, h = im.size; im = im.crop((int(crop[0]*w), int(crop[1]*h), int(crop[2]*w), int(crop[3]*h)))
    w, h = im.size; meta[name] = [w, h]
    for W in WIDTHS:
        if W >= w:  # image plus petite que ce palier : on garde sa taille d'origine sous ce nom, et on s'arrête
            im.save(os.path.join(OUT, f'{name}-{W}.webp'), 'WEBP', quality=76, method=6)
            break
        im.resize((W, round(h * W / w)), Image.LANCZOS).save(os.path.join(OUT, f'{name}-{W}.webp'), 'WEBP', quality=76, method=6)
json.dump(meta, open(os.path.join(OUT, 'sizes.json'), 'w'), indent=0)
print(len(meta), 'images')
