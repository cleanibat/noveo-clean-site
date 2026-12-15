# -*- coding: utf-8 -*-
"""Faits, avis et contenus du site Novéo Clean Services.
Règle : rien d'inventé. Chaque fait vient du site actuel noveoclean.fr, de la fiche Google
ou de l'appel du 15/12/2026. Ce qui reste à confirmer est listé dans README.md.
"""

BRAND = "Novéo Clean Services"
BRAND_SHORT = "Novéo Clean"
DOMAIN = "https://noveoclean.fr"
PHONE = "06 10 52 25 61"
PHONE_INTL = "+33610522561"
EMAIL = "contact@noveoclean.fr"
WHATSAPP = "https://wa.me/33610522561"
OWNER = "Frédéric Peres"
SIRET = "502 797 913 00022"
SIREN = "502 797 913"
LEGAL_FORM = "Entrepreneur individuel"
NAF = "81.22Z – Autres activités de nettoyage des bâtiments et nettoyage industriel"
# Siège (ancienne page confidentialité de noveoclean.fr) et adresse affichée sur la fiche Google
SIEGE = "13A chemin de la Pierre Vincent, 13220 Châteauneuf-les-Martigues"
# À renseigner (mentions légales) : None = ligne masquée
MEDIATEUR = None   # nom, adresse, site du médiateur de la consommation
RNE = None         # numéro d’immatriculation (registre national des entreprises)
TVA = None         # numéro de TVA intracommunautaire ou "TVA non applicable, art. 293 B du CGI"
STREET = "1 rue Maurice Michel"
POSTCODE = "13090"
CITY = "Aix-en-Provence"
GEO = (43.5323712, 5.43087)
GMB_CID = int("8afc9fee31e1cf47", 16)
GMB_URL = f"https://maps.google.com/?cid={GMB_CID}"
FACEBOOK = "https://www.facebook.com/profile.php?id=61577933002037"
RATING = "5,0"
RATING_VALUE = 4.97  # 34 avis à 5 étoiles + 1 à 4 étoiles, relevé le 15/12/2026
REVIEW_COUNT = 35
STAR_COUNTS = {5: 34, 4: 1, 3: 0, 2: 0, 1: 0}  # répartition Google (un avis 5★ sans texte exploitable n'est pas recopié)
HOURS_PHONE = [("Lundi – samedi", "6 h – 23 h"), ("Dimanche", "8 h – 20 h")]
HOURS_WORK = "Interventions du lundi au samedi"

# GTM : vide = snippet commenté (aperçu). Renseigner l'ID GTM-XXXXXXX à la mise en ligne.
GTM_ID = ""

# ---------------------------------------------------------------------------
# Avis Google réels (texte mot pour mot, relevés le 15/12/2026 sur la fiche Google).
# Noms abrégés en prénom + initiale. tags = mots-clés pour filtrer par page.
REVIEWS = [
    dict(n="Marie-Annick L.", d="décembre 2026", s=5, tags="vitres", t="Très contente de la prestation de nettoyage de mes vitres ! Ponctualité, professionnalisme, travail soigné et impeccable. Tout a été laissé parfaitement propre. C’est vraiment agréable de faire appel à une personne aussi sérieuse, efficace et sympathique. Je recommande les yeux fermés et n’hésiterai pas à refaire appel à vos services."),
    dict(n="Patrick", d="février 2026", s=5, tags="veranda", place="Château-Gombert", t="Très satisfait du nettoyage de ma véranda à Château Gombert. J’ai fait appel à la société Novéo Clean Services pour le nettoyage complet de ma véranda et je suis entièrement satisfait du résultat. Le gérant s’est montré très réactif dès ma demande de devis, avec un excellent suivi tout au long de la prestation. Le travail réalisé est particulièrement soigné et professionnel. Ma véranda a retrouvé tout son éclat : les vitres sont parfaitement propres et les joints ont été nettoyés en profondeur. Je recommande sans hésitation leurs services pour leur sérieux, leur réactivité et la grande qualité de leur intervention."),
    dict(n="Christel D.", d="octobre 2026", s=5, tags="vitres hauteur", t="Je suis ravie du niveau de service assuré: mes baies vitrées, difficilement accessibles et très hautes, ont été parfaitement nettoyées."),
    dict(n="Christine P.", d="octobre 2026", s=5, tags="vitres volets", t="Je voulais faire nettoyer mes volets roulants. Je suis tombée par hasard sur cette société (internet) et je suis ravie de la prestation. Efficace et précautionneux (aucune trace du passage de Frédéric). Un vrai travail de professionnel et une personne très sympathique, ce qui ne gâche rien. Je recommande vivement."),
    dict(n="Virginie M.", d="septembre 2026", s=5, tags="vitres", t="Très satisfaite de la prestation ! Quelqu’un de très sympa, agréable et consciencieux, qui prend vraiment le temps de bien faire les choses. Mes vitres sont impeccables et le prix est très correct. Je recommande à 100 % !"),
    dict(n="Marie-Louise C.", d="novembre 2026", s=5, tags="veranda vitres terrasse", t="Très satisfaite de la prestation de nettoyage de la véranda et des vitres de ma maison. J'ai refait appel à ses services pour le nettoyage de ma terrasse qui a été remis en état. Je recommande vivement"),
    dict(n="Christian S.", d="juillet 2026", s=5, tags="vitres veranda hauteur credit", t="Baies vitrées et véranda « acrobatique ». Disponible. Travail soigné. Rapide. Facturation Urssaf permettant d’éviter d’attendre le remboursement du crédit d’impôt. Et ce qui ne gâche rien très sympathique. Prestataire recommandable."),
    dict(n="Marine R.", d="juin 2026", s=5, tags="vitres terrasse volets", t="Excellente intervention sur nettoyage terrasses, baies vitrées et encadrements, volets roulants intérieurs et extérieurs, méticuleux, sérieux et agréable, professionnel que je recommande vivement ! Je referais appel à ses services !"),
    dict(n="Nathalie E.", d="juin 2026", s=5, tags="veranda vitres", t="Frédéric est très professionnel. Je l’ai fait intervenir une première fois et il a pris le temps de TOUT nettoyer y compris les montants des fenêtres de la véranda et tous les interstices et il a gratté le calcaire des vitres. Résultats bien plus durables 👍 Et la deuxième intervention encore au bout de 6 mois : rapide, efficace et de très bons conseils. Je le recommande vivement"),
    dict(n="Angélique A.", d="mai 2026", s=5, tags="vitres", t="Nouvelle prestation, nouvelle grande satisfaction ! Le travail est impeccable sur des baies vitrées difficiles. Le tout est exécuté avec une grande rapidité et efficacité. Enfin, l'approche est professionnelle et sympathique. Je recommande ++ Merci"),
    dict(n="Madjid", d="février 2026", s=5, tags="vitres", t="Excellent service de nettoyage de vitres et baies vitrées. Résultat impeccable. Frédéric est ponctuel, rapide, très professionnel et agréable. Travail propre et soigné, bien meilleur que mon précédent prestataire. Je recommande vivement Novéo Clean Services. Merci à Frédéric."),
    dict(n="Valérie B.", d="mars 2026", s=5, tags="vitres", t="Frédéric est très consciencieux quant à la qualité de son travail. Le rendu du nettoyage des vitres est toujours impeccable. Je recommande vivement."),
    dict(n="Eric T.", d="2025", s=5, tags="vitres pertuis", place="Pertuis", t="Je recommande vivement ce professionnel du lavage de vitres à Pertuis. Travail extrêmement minutieux et soigné. Mes vitres n’ont jamais été aussi brillantes et transparentes. Excellent rapport qualité prix. Je ferais de nouveau appel à ce laveur de vitres pour mes prochains nettoyages. Merci pour ce travail pro impeccable"),
    dict(n="SCI B.", d="janvier 2026", s=5, tags="pro chantier vitres aix", t="Nous avons fait appel à Novéo clean services pour un nettoyage de fin de chantier pour un local professionnel sur Aix-en-Provence de 100 m² et pour le nettoyage de nombreuses baies vitrées. Le contact a été fluide, professionnel et le travail était à la hauteur de nos attentes ! Merci, nous ferons appel régulièrement à vos services pour l'entretien de nos baies vitrées !!"),
    dict(n="Michelle G.", d="juin 2026", s=5, tags="veranda", t="Frédéric est un professionnel consciencieux, il a nettoyé ma véranda vitrée, il est arrivé à lui donner une seconde jeunesse. Vous pouvez compter sur lui, à recommander"),
    dict(n="Odile B.", d="mars 2026", s=5, tags="vitres", t="Très bons contacts et très bons résultats du nettoyage de nos grandes baies. Entièrement satisfaits de la prestation assurée par Novéo Clean."),
    dict(n="Alexandra G.", d="février 2026", s=5, tags="vitres", t="Merci à Frédéric pour son intervention sur les baies vitrées de la maison !!! Extrêmement professionnel et consciencieux, de plus toujours à l'heure. Excellent travail !!!!"),
    dict(n="Benoît R.", d="septembre 2026", s=5, tags="vitres", t="Très bonne prestation, de qualité et dans le calme. Merci."),
    dict(n="Marlyse P.", d="octobre 2026", s=5, tags="veranda", t="Excellent travail, rien à redire pour le nettoyage de la véranda."),
    dict(n="David J.", d="2025", s=5, tags="vitres", t="Très professionnel, ponctuel, consciencieux. C'est un véritable perfectionniste pour notre plus grande satisfaction. Je ferai à nouveau appel à lui. Je recommande vivement."),
    dict(n="Loïs B.", d="avril 2026", s=5, tags="vitres credit", t="J'ai été très contente du travail sur mes portes-fenêtres, travail soigné, impeccable. Mille merci, je recommande. Avec le crédit d'impôt, impeccable."),
    dict(n="Jean-Marc P.", d="mars 2026", s=5, tags="veranda", t="Super professionnel qui réalise un travail de pro, véranda faite à fond, montants alu et vitres, je recommande ce professionnel"),
    dict(n="Thomas V.", d="mars 2026", s=5, tags="vitres", t="Super entreprise pour du nettoyage de vitres, confiance à 100 %, je recommande"),
    dict(n="Eric D.", d="février 2026", s=4, tags="vitres", t="J’ai fait appel à cette entreprise pour ma maison. Sérieux, professionnel. Je recommande, ne pouvant le faire moi-même. Je recommande !!!"),
    dict(n="Martine D.", d="2025", s=5, tags="vitres", t="Travail exemplaire, méticuleux, résultat parfait. Personne très professionnelle et aimable. Très satisfaite, je recommande vivement."),
    dict(n="Monique B.", d="juillet 2026", s=5, tags="vitres", t="Très sérieux, très professionnel, travail parfait"),
    dict(n="Sylvie F.", d="février 2026", s=5, tags="vitres", t="Prestation au top. Frédéric, un pro du nettoyage vitres. Consciencieux dans son travail, à l’écoute"),
    dict(n="Rafael R.", d="juin 2026", s=5, tags="vitres", t="Travail soigné, nous n'hésiterons pas à solliciter Frédéric une nouvelle fois !"),
    dict(n="Eric M.", d="mai 2026", s=5, tags="vitres", t="Très professionnel, ponctuel et travail très soigné. Je recommande."),
    dict(n="Jeany R.", d="mai 2026", s=5, tags="veranda", t="Très satisfaite du travail réalisé par Frédéric sur ma véranda."),
    dict(n="Éric Z.", d="2025", s=5, tags="vitres", t="Professionnels, travail méticuleux, soigné, organisé. Je recommande vivement"),
    dict(n="Marie M.", d="2025", s=5, tags="vitres", t="Travail sérieux et professionnel, je recommande"),
    dict(n="Loïc P.", d="décembre 2026", s=5, tags="vitres", t="Parfait !!"),
]

def reviews_for(tags, n=6, min_len=60):
    """Avis dont un tag correspond, les plus détaillés d'abord ; complétés par les meilleurs avis généraux."""
    tags = tags.split()
    hit = [r for r in REVIEWS if any(t in r["tags"].split() for t in tags) and len(r["t"]) >= min_len]
    rest = [r for r in REVIEWS if r not in hit and len(r["t"]) >= 90]
    return (hit + rest)[:n]

# ---------------------------------------------------------------------------
ZONE_MAIN = ["Aix-en-Provence", "Martigues", "Côte Bleue", "Châteauneuf-les-Martigues", "Bouc-Bel-Air", "Pertuis"]
ZONE_ALL = ["Aix-en-Provence", "Martigues", "Carry-le-Rouet", "Sausset-les-Pins", "Ensuès-la-Redonne",
            "Châteauneuf-les-Martigues", "Bouc-Bel-Air", "Gardanne", "Fuveau", "Pélissanne", "Ventabren",
            "Venelles", "Rognes", "Saint-Cannat", "Pertuis", "Cadenet", "La Tour-d’Aigues"]

# ---------------------------------------------------------------------------
# Prestations. url = chemin conservé de l'ancien site WordPress (indexation).
SERVICES = [
  dict(
    key="vitres", url="service/fenetres-chassis/", nav="Vitres & baies vitrées", short="Vitres & baies",
    card="Fenêtres, baies coulissantes, Velux, verrières et volets roulants, dedans comme dehors.",
    badge="Le plus demandé", img="vitre-mousse", alt="Vitre couverte de mousse de lavage avant le passage de la raclette",
    title="Nettoyage de vitres et baies vitrées à Aix-en-Provence | Novéo Clean",
    desc="Vitres, baies vitrées, Velux, verrières et volets roulants nettoyés sans traces, cadres et rails compris. Crédit d'impôt 50 %. Devis gratuit sous 24 h.",
    kicker="Particuliers & professionnels",
    h1="Nettoyage de vitres et baies vitrées, <em>cadres et rails compris</em>",
    lead="Fenêtres, grandes baies, portes-fenêtres, Velux, verrières de cuisine : nous lavons le verre, puis les encadrements, les rebords et les glissières. Les surfaces hautes sont traitées à la perche alimentée en eau pure, depuis le sol.",
    hero="fred-perche", hero_alt="Frédéric nettoie une baie vitrée à la perche télescopique",
    includes=[
      ("Vitres intérieur et extérieur", "Mouilleur, raclette et finition à la microfibre, sans auréoles."),
      ("Cadres, rebords et rails", "Les encadrements et les glissières des baies sont lavés, pas seulement le verre."),
      ("Velux et fenêtres de toit", "Par l’intérieur ou par le toit, avec harnais quand l’accès l’exige."),
      ("Verrières intérieures", "Verrières de cuisine, cloisons vitrées, escaliers : les deux faces, sans démontage."),
      ("Volets roulants", "Lames et caissons extérieurs nettoyés à la demande."),
      ("Calcaire et embruns", "Dépôts de calcaire et voile salé du bord de mer retirés au grattoir et au produit adapté."),
    ],
    gallery=[("vitre-mousse","Mouillage d’une baie avant raclage"),("vitre-velux-toit","Velux nettoyé depuis le toit, tuiles canal"),("rail-baie","Nettoyage d’un rail de baie coulissante"),("avant-apres-vitre","Fenêtre avant et après nettoyage"),("baie-platanes","Grande verrière d’angle face aux platanes"),("fred-raclette","Finition des montants d’une baie"),("baie-maison","Baie vitrée d’une maison après passage"),("fenetres-loft","Fenêtres d’atelier à petits carreaux")],
    review_tags="vitres hauteur volets credit", form="vitres",
    extra="credit",
    faq=[
      ("Combien coûte un nettoyage de vitres ?", "Le prix dépend du nombre de vitres, de leur taille, de l’accès (plain-pied, étage, hauteur) et de la fréquence. Nous vous répondons sous 24 h et passons voir sur place ; pour un petit chantier, des photos suffisent parfois."),
      ("Le crédit d’impôt s’applique-t-il ?", "Oui, pour le nettoyage de vitres au domicile d’un particulier. Avec l’avance immédiate de l’Urssaf, vous ne réglez que la moitié de la facture, sans attendre votre déclaration."),
      ("Comment nettoyez-vous les vitres en hauteur ?", "Avec une perche télescopique alimentée en eau pure : l’eau débarrassée de son calcaire sèche sans laisser de traces. Pour les Velux et les accès difficiles, nous travaillons avec un harnais."),
      ("À quelle fréquence faire laver ses vitres ?", "Cela dépend de l’exposition : mistral, pollens, pins ou embruns encrassent plus vite. Nos clients choisissent un passage mensuel, trimestriel ou annuel ; nous vous conseillons selon votre maison."),
      ("Faites-vous aussi les volets roulants ?", "Oui, lames et caissons extérieurs, sur demande, au même passage que les vitres."),
    ],
  ),
  dict(
    key="veranda", url="service/verandas/", nav="Vérandas", short="Vérandas",
    card="Toit vitré, parois, montants alu et joints : la lumière revient dans la pièce.",
    badge="", img="veranda-jacuzzi", alt="Véranda vitrée avec spa nettoyée à Carry-le-Rouet",
    title="Nettoyage de véranda à Aix-en-Provence et Côte Bleue | Novéo Clean",
    desc="Nettoyage complet de véranda : toiture vitrée deux faces, parois, structure alu et joints, traitement anti-mousse. Verre ou polycarbonate. Devis gratuit.",
    kicker="Verre trempé, feuilleté ou polycarbonate",
    h1="Nettoyage de véranda, <em>toit et parois</em>",
    lead="Dépôts verts, calcaire, poussière du mistral : en Provence, une véranda se ternit vite. Nous nettoyons la toiture vitrée des deux côtés, les parois et les baies coulissantes, puis la structure aluminium et les joints.",
    hero="veranda-jacuzzi", hero_alt="Véranda vitrée avec spa après nettoyage",
    includes=[
      ("Toiture vitrée, deux faces", "Le toit est lavé dessus et dessous, là où la saleté se voit le plus."),
      ("Parois et baies coulissantes", "Vitrages latéraux, portes et rails remis à nu."),
      ("Structure alu et joints", "Montants, chéneaux et joints nettoyés en profondeur."),
      ("Feuilles et débris", "Le toit est débarrassé des aiguilles de pin et des feuilles avant lavage."),
      ("Traitement anti-mousse", "Une application préventive espace l’apparition des dépôts verts."),
      ("Accès sécurisé", "Matériel adapté aux toitures de véranda et aux accès en hauteur."),
    ],
    gallery=[("veranda-jacuzzi","Véranda avec spa, Carry-le-Rouet"),("veranda-toit","Toit de véranda vu d’en haut"),("veranda-salle","Véranda salle à manger, toit ouvrant"),("veranda-jardin","Véranda sur jardin fleuri"),("veranda-restaurant","Véranda d’un restaurant"),("veranda-toit-apres","Toit de véranda après nettoyage"),("veranda-fuveau","Véranda à Fuveau"),("veranda-blanche","Véranda en aluminium blanc")],
    review_tags="veranda", form="veranda",
    faq=[
      ("À quelle fréquence nettoyer une véranda en Provence ?", "Une à deux fois par an : poussière et pollen au printemps, dépôts verts à l’automne. Le traitement anti-mousse allonge l’intervalle entre deux passages."),
      ("Intervenez-vous sur les toits en polycarbonate ?", "Oui. Verre trempé, verre feuilleté, polycarbonate simple ou alvéolaire : les produits et les outils sont choisis selon le matériau."),
      ("Et mes plantes, mon mobilier ?", "Nous protégeons ce qui doit l’être avant de commencer et utilisons des produits adaptés à un espace de vie."),
      ("Le crédit d’impôt s’applique-t-il ?", "Le nettoyage des vitrages de la véranda, au domicile d’un particulier, relève du nettoyage de vitres. Nous vous le précisons sur le devis."),
    ],
  ),
  dict(
    key="pro", url="service/vitrines-de-commerce/", nav="Vitrines & locaux pro", short="Vitrines & pros",
    card="Commerces, bureaux, cabinets : passages réguliers, hors horaires d’ouverture si besoin.",
    badge="Contrat d’entretien", img="vitrine-velo", alt="Vitrine d’un magasin de vélos pendant le nettoyage",
    title="Nettoyage de vitrines et locaux professionnels, Aix et Martigues | Novéo",
    desc="Vitrines, portes d'entrée, enseignes et vitrages de bureaux : passages hebdomadaires, bimensuels ou mensuels, hors heures d'ouverture. Devis gratuit.",
    kicker="Commerces, bureaux, cabinets",
    h1="Nettoyage de vitrines <em>et de locaux professionnels</em>",
    lead="Une vitrine nette fait entrer les clients. Nous assurons l’entretien de vos vitrines, portes et enseignes à la fréquence qui vous convient, avant l’ouverture ou après la fermeture.",
    hero="vitrine-velo", hero_alt="Nettoyage de la vitrine d’un magasin de vélos",
    includes=[
      ("Vitrines et portes d’entrée", "Verre, cadres et poignées, côté rue et côté boutique."),
      ("Enseignes et devantures", "Caissons, lettrages et bandeaux dépoussiérés."),
      ("Passage régulier", "Chaque semaine, tous les quinze jours ou chaque mois, selon votre activité."),
      ("Hors horaires d’ouverture", "Tôt le matin ou après la fermeture, sans gêner vos clients."),
      ("Bureaux et cabinets", "Vitrages, cloisons vitrées et parois de salles d’attente."),
      ("Fin de travaux", "Remise au propre d’un local avant ouverture ou après rénovation."),
    ],
    sectors=["Boutiques", "Restaurants", "Boulangeries", "Pharmacies", "Agences immobilières", "Cabinets médicaux", "Showrooms", "Bureaux"],
    gallery=[("vitrine-velo","Magasin de vélos"),("vitrine-montres","Boutique d’horlogerie"),("vitrine-supermarche","Supermarché, Gardanne"),("vitrine-pertuis","Restaurant, Pertuis"),("vitrine-boutique","Vitrine de boutique"),("local-pro","Local d’activité, bardage"),("cabinet-vert","Cabinet, salle d’accueil"),("vitrine-cafe","Café-restaurant")],
    review_tags="pro chantier", form="pro",
    faq=[
      ("Proposez-vous des contrats d’entretien ?", "Oui. Un passage planifié chaque semaine, tous les quinze jours ou chaque mois : votre vitrine reste nette en continu et le tarif tient compte de la régularité."),
      ("Pouvez-vous venir avant l’ouverture ?", "Oui, nous intervenons tôt le matin ou après la fermeture pour ne pas gêner votre activité."),
      ("Intervenez-vous dans les bureaux et les cabinets ?", "Oui : vitrages, cloisons vitrées et salles d’attente, avec une facture au nom de l’entreprise."),
      ("Intervenez-vous après des travaux ?", "Oui, voir notre page nettoyage de fin de chantier : films de protection, traces de plâtre, de peinture et de silicone."),
    ],
  ),
  dict(
    key="toiture", url="service/nettoyage-de-toiture/", nav="Toiture", short="Toiture",
    card="Nettoyage, démoussage et traitement des tuiles, hydrofuge en option.",
    badge="", img="velux-tuiles", alt="Tuiles canal couvertes de mousse et d’aiguilles de pin autour d’un Velux",
    title="Nettoyage et démoussage de toiture autour d'Aix-en-Provence | Novéo",
    desc="Nettoyage de toiture basse pression, démoussage, traitement anti-mousse et hydrofuge en option. Tuiles canal, romanes, mécaniques. Visite et devis gratuits.",
    kicker="Tuiles canal, romanes et mécaniques",
    h1="Nettoyage et démoussage <em>de toiture</em>",
    lead="Mousse côté nord, lichens, traces noires sous les pins : nous nettoyons vos tuiles à basse pression, appliquons un traitement anti-mousse et proposons un hydrofuge pour espacer les entretiens.",
    hero="velux-tuiles", hero_alt="Tuiles canal couvertes de mousse et d’aiguilles de pin",
    signs=[
      ("Mousse entre les tuiles", "Elle retient l’eau et finit par soulever les tuiles."),
      ("Lichens et taches", "Plaques blanches ou orangées qui s’incrustent dans la terre cuite."),
      ("Traces noires", "Algues et pollution, souvent sous les arbres et côté nord."),
      ("Tuiles qui boivent l’eau", "Une tuile poreuse sèche lentement et vieillit plus vite."),
    ],
    steps_custom=[
      ("Visite et devis", "Nous mesurons la toiture et regardons l’état des tuiles avant de chiffrer."),
      ("Nettoyage basse pression", "Les mousses et salissures partent sans décaper la tuile."),
      ("Traitement anti-mousse", "Il agit sur les spores restantes et ralentit la repousse."),
      ("Hydrofuge en option", "Incolore ou coloré, il limite l’absorption de l’eau."),
    ],
    illus=[("toiture-avant","Tuiles mécaniques couvertes de mousse et de lichens"),("toiture-apres","Tuiles mécaniques nettoyées et traitées"),("toiture-avant2","Mousses et traces noires sur une toiture en tuiles"),("toiture-apres2","Toiture en tuiles après nettoyage")],
    gallery=[("velux-tuiles","Tuiles canal, mousses et aiguilles de pin"),("vitre-velux-toit","Intervention sur un toit en tuiles canal"),("fenetre-provence","Avancée de toit en tuiles provençales")],
    review_tags="", form="toiture", stock_photos=True,
    faq=[
      ("Combien de temps dure le nettoyage d’une toiture ?", "Cela dépend de la surface, de la pente et de l’état des tuiles. La durée est indiquée sur le devis, après la visite."),
      ("Utilisez-vous la haute pression ?", "Non : une pression trop forte arrache la surface de la tuile. Nous travaillons à basse pression, avec un produit adapté."),
      ("L’hydrofuge est-il obligatoire ?", "Non, c’est une option. Il ralentit l’absorption de l’eau et espace les entretiens ; nous vous disons à la visite s’il est utile sur vos tuiles."),
      ("Le devis est-il gratuit ?", "Oui. Nous passons voir la toiture, sans engagement, et vous envoyons un devis détaillé."),
      ("Le crédit d’impôt s’applique-t-il ?", "Non, le nettoyage de toiture n’ouvre pas droit au crédit d’impôt des services à la personne."),
    ],
  ),
  dict(
    key="facade", url="service/nettoyage-des-facades-et-bardages/", nav="Façades", short="Façades",
    card="Enduits, pierre et bardages débarrassés des traces noires et des algues.",
    badge="", img="facade-pierre", alt="Maison avec façade en enduit et parement de pierre",
    title="Nettoyage de façades et bardages autour d'Aix-en-Provence | Novéo",
    desc="Nettoyage de façade basse pression adapté au support : enduit, pierre, bardage métal ou PVC. Traces noires, algues, pollution. Visite et devis gratuits.",
    kicker="Maisons, copropriétés, locaux",
    h1="Nettoyage de façade, <em>l’éclat sans ravalement</em>",
    lead="Coulures, traces noires, voile vert au pied des murs : un nettoyage adapté au support redonne sa couleur à la façade, pour une fraction du prix d’un ravalement.",
    hero="facade-pierre", hero_alt="Maison avec façade en enduit et parement de pierre",
    includes=[
      ("Enduits et crépis", "Pression et produit choisis selon l’enduit, pour ne pas l’abîmer."),
      ("Pierre et parements", "Pierre naturelle et parements nettoyés en préservant la pierre."),
      ("Bardages métal et PVC", "Rinçage et produit adapté à chaque matériau."),
      ("Traces noires et algues", "Traitement des salissures organiques, au pied des murs comme sous les toits."),
      ("Traitement anti-mousse", "Il ralentit le retour des algues sur les façades à l’ombre."),
      ("Tous bâtiments", "Maisons individuelles, copropriétés, locaux commerciaux et d’activité."),
    ],
    illus=[("facade-avant","Façade en brique encrassée"),("facade-apres","Façade en brique nettoyée"),("facade-avant2","Traces noires et coulures sur un mur"),("facade-apres2","Mur nettoyé")],
    gallery=[("facade-pierre","Façade enduit et parement de pierre"),("facade-enduit-rose","Façade en enduit rosé"),("facade-beige","Façade en enduit beige"),("local-pro","Bardage d’un local d’activité")],
    review_tags="", form="facade", stock_photos=True,
    faq=[
      ("Le nettoyage abîme-t-il l’enduit ?", "Non, si la pression et le produit sont adaptés au support. Nous les choisissons après avoir vu l’enduit lors de la visite."),
      ("Quelle différence avec un ravalement ?", "Le ravalement refait l’enduit ou la peinture. Le nettoyage retire les salissures : il suffit souvent quand l’enduit est sain, pour un coût bien inférieur."),
      ("Intervenez-vous en copropriété ?", "Oui, sur devis adressé au syndic ou au conseil syndical."),
      ("Le devis est-il gratuit ?", "Oui, après une visite sur place sans engagement."),
    ],
  ),
  dict(
    key="terrasse", url="service/terrasses/", nav="Terrasses & garde-corps", short="Terrasses",
    card="Dallages, carrelage, bois et garde-corps en verre, y compris en bord de mer.",
    badge="", img="garde-corps-mer", alt="Garde-corps en verre face à la mer sur la Côte Bleue",
    title="Nettoyage de terrasses et garde-corps en verre | Novéo Clean Services",
    desc="Terrasses, balcons, allées et garde-corps en verre nettoyés : pierre, carrelage, béton, granito, bois. Dépôts de sel en bord de mer. Devis gratuit.",
    kicker="Terrasses, balcons, allées, garde-corps",
    h1="Nettoyage de terrasses <em>et garde-corps en verre</em>",
    lead="Dallage noirci, joints verts, garde-corps couverts de sel : nous nettoyons le revêtement selon sa nature et rendons leur transparence aux garde-corps, de la piscine au balcon vue mer.",
    hero="garde-corps-mer", hero_alt="Terrasse et garde-corps en verre face à la mer",
    includes=[
      ("Tous revêtements", "Pierre naturelle, carrelage, béton, granito, bois et composite."),
      ("Mousses et algues", "Traitement des joints et des zones à l’ombre."),
      ("Garde-corps en verre", "Panneaux nettoyés sans traces, pinces et poteaux compris."),
      ("Sel et embruns", "Dépôts salins retirés sur les terrasses de la Côte Bleue."),
      ("Balcons et allées", "Mêmes soins pour les balcons, escaliers extérieurs et allées."),
      ("Mobilier de jardin", "Tables et chaises lavées au même passage, sur demande."),
    ],
    gallery=[("garde-corps-mer","Garde-corps vue mer, Côte Bleue"),("garde-corps-aix","Garde-corps de piscine, Aix-en-Provence"),("terrasse-granito","Terrasse en granito : zone nettoyée et zone d’origine"),("terrasse-machine","Nettoyage d’une dalle à la machine"),("garde-corps-piscine","Garde-corps de piscine"),("terrasse-escalier","Terrasse bois et garde-corps à câbles")],
    review_tags="terrasse", form="terrasse",
    faq=[
      ("Quels revêtements nettoyez-vous ?", "Pierre naturelle, carrelage, béton, granito, bois exotique et composite. Le matériel et la pression changent selon le revêtement."),
      ("Les garde-corps en bord de mer s’encrassent vite, que faire ?", "Le sel des embruns forme un voile qui revient vite : un passage régulier, au même rythme que les vitres, garde la vue dégagée."),
      ("Quelle saison pour nettoyer une terrasse ?", "Au printemps pour profiter de l’été, ou à l’automne après la chute des feuilles et des aiguilles."),
      ("Le devis est-il gratuit ?", "Oui. Envoyez quelques photos ou demandez une visite."),
    ],
  ),
]

# Ordre d'affichage : les 3 prestations principales d'abord (vitres, toiture, façade)
_ORDER = ["vitres", "toiture", "facade", "veranda", "pro", "terrasse"]
SERVICES = sorted(SERVICES, key=lambda x: _ORDER.index(x["key"]))

SERVICES_MORE = [
  dict(
    key="chantier", url="service/nettoyage-fin-de-chantier/", nav="Fin de chantier", short="Fin de chantier",
    card="Films, plâtre, peinture et silicone retirés des vitrages avant la remise des clés.",
    img="local-fin-chantier", alt="Local professionnel après nettoyage de fin de chantier",
    title="Nettoyage de fin de chantier à Aix-en-Provence | Novéo Clean Services",
    desc="Nettoyage de fin de chantier pour artisans, constructeurs et particuliers : films de protection, traces de plâtre, peinture, silicone, vitrages et huisseries.",
    kicker="Artisans, constructeurs, particuliers après travaux",
    h1="Nettoyage <em>de fin de chantier</em>",
    lead="Vous livrez une maison, un local ou un appartement rénové ? Nous retirons films et traces sur les vitrages et les huisseries, pour une remise des clés sans retouche.",
    hero="local-fin-chantier", hero_alt="Local professionnel propre après travaux",
    includes=[
      ("Films de protection", "Retirés des vitrages et des menuiseries."),
      ("Plâtre, peinture, colle, silicone", "Traces enlevées au grattoir et au produit adapté, sans rayer."),
      ("Vitrages et huisseries", "Toutes les surfaces vitrées, cadres et seuils."),
      ("Local complet", "Sols, dépoussiérage et faïence quand le chantier le demande."),
      ("Délais tenus", "Devis rapide et intervention sous 48 h pour respecter votre date de livraison."),
      ("Partenariat artisans", "La prestation peut s’intégrer à votre facture finale."),
    ],
    gallery=[("local-fin-chantier","Local commercial après travaux, Aix-en-Provence"),("local-fin-chantier2","Le même local, vue d’ensemble"),("baies-pelissanne","Baies vitrées après chantier, Pélissanne")],
    review_tags="chantier pro", form="chantier",
    faq=[
      ("Travaillez-vous en sous-traitance pour les artisans ?", "Oui. Constructeurs, menuisiers, maîtres d’œuvre : nous intervenons pour votre client, avant la remise des clés."),
      ("Quel délai ?", "Devis rapide et intervention sous 48 h selon le planning, pour tenir votre date de livraison."),
      ("Faites-vous les sols ?", "Oui sur un local ou un appartement : aspiration, lavage des sols, dépoussiérage, faïence et vitrages."),
    ],
  ),
  dict(
    key="edl", url="service/nettoyage-avant-etat-des-lieux/", nav="Avant état des lieux", short="État des lieux",
    card="Vitres, miroirs et parois de douche impeccables avant le passage de l’expert.",
    img="fenetre-rideaux", alt="Fenêtre propre dans un appartement",
    title="Nettoyage avant état des lieux, Aix-en-Provence | Novéo Clean Services",
    desc="Nettoyage avant état des lieux : vitres intérieur et extérieur, miroirs, parois de douche, carrelage mural. Nous repassons si l'expert relève une remarque.",
    kicker="Locataires, propriétaires, agences",
    h1="Nettoyage <em>avant état des lieux</em>",
    lead="Les vitres et les surfaces vitrées sont parmi les premiers points relevés à la sortie d’un logement. Nous les remettons au propre avant le passage de l’expert.",
    hero="porte-fenetre", hero_alt="Porte-fenêtre propre ouvrant sur un jardin",
    includes=[
      ("Toutes les vitres", "Intérieur et extérieur, cadres et rebords compris."),
      ("Miroirs et parois de douche", "Calcaire et traces de savon retirés."),
      ("Carrelage mural", "Traces et éclaboussures nettoyées."),
      ("Contrôle avant l’expert", "Nous vérifions chaque surface avant de partir."),
      ("Nous repassons", "Si l’expert relève une remarque sur la propreté des vitres, nous revenons sans frais."),
      ("Agences et propriétaires", "Intervention entre deux locations, sur simple appel."),
    ],
    gallery=[("fenetre-rideaux","Fenêtre d’appartement après nettoyage"),("porte-fenetre","Porte-fenêtre sur jardin"),("fenetre-bandeau","Fenêtre bandeau en façade")],
    review_tags="vitres", form="vitres",
    faq=[
      ("Combien de temps avant l’état des lieux faut-il réserver ?", "Le plus tôt possible : nous calons l’intervention juste avant votre rendez-vous de sortie."),
      ("Que se passe-t-il si l’expert relève une remarque ?", "Si la remarque porte sur la propreté des vitres, nous repassons sans frais."),
    ],
  ),
]
ALL_SERVICES = SERVICES + SERVICES_MORE
SERVICE_BY_KEY = {s["key"]: s for s in ALL_SERVICES}

# Choix proposés dans le formulaire (valeur envoyée = libellé)
FORM_SERVICES = [("vitres","Vitres / baies vitrées"),("toiture","Toiture"),("facade","Façade"),("veranda","Véranda"),("pro","Vitrine / local pro"),("terrasse","Terrasse / garde-corps"),("chantier","Fin de chantier"),("autre","Autre")]

# ---------------------------------------------------------------------------
# Pages ville conservées (mêmes adresses que l'ancien site). Les doublons « laveur-de-vitres-* »
# de l'ancien site sont redirigés en 301 vers ces pages (.htaccess).
CITIES = [
  dict(slug="nettoyage-de-vitres-aix-en-provence", name="Aix-en-Provence", cp="13090 / 13100",
       intro="Des appartements du centre ancien aux bastides de la campagne aixoise, nous nettoyons les vitres, les baies et les vérandas des particuliers, et les vitrines des commerces du centre comme des zones d’activité.",
       local=[("Mistral et platanes", "Poussière et pollen se déposent vite sur les vitrages exposés au nord-ouest."),("Immeubles à étages", "Perche à eau pure depuis le sol : pas besoin d’ouvrir chez vous pour l’extérieur."),("Commerces du centre", "Passages tôt le matin, avant l’ouverture des boutiques.")],
       areas=["Centre-ville", "Jas de Bouffan", "Les Milles", "Luynes", "Puyricard", "Célony", "La Duranne"],
       near=["Venelles", "Éguilles", "Le Tholonet", "Bouc-Bel-Air", "Ventabren", "Gardanne"],
       links=["nettoyage-de-vitres-bouc-bel-air","nettoyage-de-vitres-pertuis","nettoyage-de-vitres-martigues"],
       photo="garde-corps-aix", photo_alt="Garde-corps de piscine nettoyé à Aix-en-Provence", review_place=None),
  dict(slug="nettoyage-de-vitres-martigues", name="Martigues", cp="13500",
       intro="Entre l’étang de Berre et la mer, les vitres de Martigues prennent le sel, le vent et la poussière. Nous intervenons chez les particuliers comme chez les commerçants, de Jonquières à Carro.",
       local=[("Sel et vent", "Le voile salé se redépose vite : un passage régulier garde les baies claires."),("Maisons et appartements", "Fenêtres, baies, vérandas et garde-corps de balcon."),("Commerces", "Vitrines entretenues à la semaine ou au mois.")],
       areas=["Jonquières", "L’Île", "Ferrières", "Carro", "La Couronne", "Saint-Julien"],
       near=["Châteauneuf-les-Martigues", "Sausset-les-Pins", "Port-de-Bouc", "Saint-Mitre-les-Remparts"],
       links=["nettoyage-de-vitres-chateauneuf-les-martigues","nettoyage-de-vitres-sausset-les-pins","nettoyage-de-vitres-carry-le-rouet"],
       photo="baie-vue-ville", photo_alt="Baie vitrée nettoyée avec vue dégagée", review_place=None),
  dict(slug="nettoyage-de-vitres-bouc-bel-air", name="Bouc-Bel-Air", cp="13320",
       intro="Entre Aix et Marseille, les villas de Bouc-Bel-Air vivent sous les pins : aiguilles, pollen et poussière s’accrochent aux baies vitrées et aux toits de véranda. Nous les remettons à nu.",
       local=[("Sous les pins", "Résine et pollen demandent un lavage soigné, pas un simple rinçage."),("Grandes baies", "Baies coulissantes et rails nettoyés à chaque passage."),("Vérandas", "Toit vitré débarrassé des aiguilles avant lavage.")],
       areas=[],
       near=["Cabriès", "Simiane-Collongue", "Gardanne", "Les Pennes-Mirabeau", "Aix-en-Provence"],
       links=["nettoyage-de-vitres-aix-en-provence","nettoyage-de-vitres-chateauneuf-les-martigues","nettoyage-de-vitres-martigues"],
       photo="baie-maison", photo_alt="Baie vitrée de maison après nettoyage", review_place=None),
  dict(slug="nettoyage-de-vitres-pertuis", name="Pertuis", cp="84120",
       intro="Porte du Luberon, Pertuis mêle maisons de village, mas et commerces du centre. Nous y entretenons vitres, vérandas et vitrines, comme celle de ce restaurant de la ville.",
       local=[("Calcaire", "Eau dure et poussière agricole : grattage du calcaire quand il s’est incrusté."),("Vitrines du centre", "Passages réguliers pour les commerçants."),("Mas et maisons", "Grandes ouvertures et vérandas exposées au sud.")],
       areas=[],
       near=["La Tour-d’Aigues", "Villelaure", "Mirabeau", "Meyrargues", "Cadenet"],
       links=["nettoyage-de-vitres-cadenet","nettoyage-de-vitres-aix-en-provence","nettoyage-de-vitres-bouc-bel-air"],
       photo="vitrine-pertuis", photo_alt="Vitrine d’un restaurant de Pertuis", review_place="Pertuis"),
  dict(slug="nettoyage-de-vitres-cadenet", name="Cadenet", cp="84160",
       intro="Au-dessus de la Durance, Cadenet et le Sud Luberon comptent de nombreuses maisons de pierre avec vérandas plein sud. Nous y nettoyons vitres, baies et toitures vitrées.",
       local=[("Vérandas plein sud", "Le soleil cuit les dépôts : un lavage doux, puis la raclette."),("Maisons de pierre", "Fenêtres à petits carreaux et volets traités avec soin."),("Sud Luberon", "Nous intervenons de Pertuis à Cadenet et La Tour-d’Aigues.")],
       areas=[],
       near=["Lourmarin", "Lauris", "Villelaure", "Pertuis", "Puyvert"],
       links=["nettoyage-de-vitres-pertuis","nettoyage-de-vitres-aix-en-provence","nettoyage-de-vitres-bouc-bel-air"],
       photo="fenetre-provence", photo_alt="Fenêtre sous des tuiles provençales", review_place=None),
  dict(slug="nettoyage-de-vitres-sausset-les-pins", name="Sausset-les-Pins", cp="13960",
       intro="Face à la mer, les villas de Sausset-les-Pins ont de grandes baies et des garde-corps en verre que les embruns voilent en quelques semaines. Nous leur rendons leur transparence.",
       local=[("Embruns salés", "Le sel se dépose en couche fine : produit adapté, puis rinçage à l’eau pure."),("Garde-corps en verre", "Panneaux, pinces et poteaux nettoyés."),("Vue mer", "Grandes baies et vérandas nettes toute la saison.")],
       areas=[],
       near=["Carry-le-Rouet", "Ensuès-la-Redonne", "Martigues", "Châteauneuf-les-Martigues"],
       links=["nettoyage-de-vitres-carry-le-rouet","nettoyage-de-vitres-ensues-la-redonne-2","nettoyage-de-vitres-martigues"],
       photo="garde-corps-mer", photo_alt="Garde-corps en verre face à la mer", review_place=None),
  dict(slug="nettoyage-de-vitres-ensues-la-redonne-2", name="Ensuès-la-Redonne", cp="13820",
       intro="Des calanques de la Redonne et du Méjean aux maisons accrochées à la colline, Ensuès-la-Redonne cumule vent, sel et accès parfois raides. Nous venons avec la perche et le matériel adapté.",
       local=[("Accès difficiles", "Perche télescopique pour les baies en hauteur et les terrasses en pente."),("Sel et vent", "Dépôts salins retirés des vitrages et garde-corps."),("Calanques", "La Redonne, la Madrague-de-Gignac, le Méjean.")],
       areas=["La Redonne", "La Madrague-de-Gignac", "Le Méjean"],
       near=["Carry-le-Rouet", "Le Rove", "Gignac-la-Nerthe", "Châteauneuf-les-Martigues"],
       links=["nettoyage-de-vitres-carry-le-rouet","nettoyage-de-vitres-sausset-les-pins","nettoyage-de-vitres-chateauneuf-les-martigues"],
       photo="garde-corps-piscine", photo_alt="Garde-corps de piscine en verre", review_place=None),
  dict(slug="nettoyage-de-vitres-carry-le-rouet", name="Carry-le-Rouet", cp="13620",
       intro="Autour du port de Carry-le-Rouet, les villas s’ouvrent sur la mer par de grandes baies et des vérandas. Nous y avons notamment nettoyé cette véranda avec spa, toit et parois.",
       local=[("Vérandas vue mer", "Toit vitré et parois lavés des deux côtés."),("Baies coulissantes", "Rails débarrassés du sable et du sel."),("Garde-corps", "Panneaux de verre sans traces autour des piscines.")],
       areas=[],
       near=["Sausset-les-Pins", "Ensuès-la-Redonne", "Châteauneuf-les-Martigues", "Gignac-la-Nerthe"],
       links=["nettoyage-de-vitres-sausset-les-pins","nettoyage-de-vitres-ensues-la-redonne-2","nettoyage-de-vitres-martigues"],
       photo="veranda-jacuzzi", photo_alt="Véranda avec spa nettoyée à Carry-le-Rouet", review_place=None),
  dict(slug="nettoyage-de-vitres-chateauneuf-les-martigues", name="Châteauneuf-les-Martigues", cp="13220",
       intro="Entre Martigues, l’étang de Bolmon et la Côte Bleue, Châteauneuf-les-Martigues compte surtout des maisons individuelles et des résidences. Nous y nettoyons vitres, baies et vérandas.",
       local=[("Maisons individuelles", "Fenêtres, baies, portes-fenêtres et volets roulants."),("Vérandas", "Toit et parois, structure alu et joints."),("Commerces", "Vitrines entretenues sur contrat.")],
       areas=[],
       near=["Marignane", "Martigues", "Gignac-la-Nerthe", "Carry-le-Rouet", "Ensuès-la-Redonne"],
       links=["nettoyage-de-vitres-martigues","nettoyage-de-vitres-carry-le-rouet","nettoyage-de-vitres-ensues-la-redonne-2"],
       photo="baie-terrasse-bois", photo_alt="Baie vitrée sur terrasse en bois", review_place=None),
]

# Articles de blog conservés (mêmes adresses). Les 3 articles vides de 2025 sont redirigés (.htaccess).
POSTS = [
  dict(url="2026/11/14/nettoyage-vitrine-commerce-noel/", wp_slug="nettoyage-vitrine-commerce-noel", date="2026-11-14", img="vitrine-montres",
       title="Vitrines de commerce : bien préparer sa façade avant Noël"),
  dict(url="2026/11/13/nettoyage-vitres-hauteur-perche-eau-pure/", wp_slug="nettoyage-vitres-hauteur-perche-eau-pure", date="2026-11-13", img="fred-perche",
       title="Vitres en hauteur ou difficiles d’accès : pourquoi la perche et l’eau pure changent tout"),
  dict(url="2025/09/27/comment-entretenir-sa-veranda-en-region-paca/", wp_slug="comment-entretenir-sa-veranda-en-region-paca", date="2025-09-27", img="veranda-toit",
       title="Comment bien entretenir sa véranda en région PACA ?"),
]
