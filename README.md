# Novéo Clean Services – refonte du site noveoclean.fr (V1)

Site statique (HTML/CSS/JS, sans CMS) généré par `build.py` à partir de `src/data.py`.

- Aperçu (non indexé, formulaire simulé) : https://cleanibat.github.io/noveo-clean-site/
- Production : `python3 build.py` → `dist/` (à déployer sur l'hébergeur, `.htaccess` et `contact.php` inclus)
- Aperçu : `python3 build.py --preview` → `docs/` (servi par GitHub Pages)
- Images : `python3 tools/images.py <dossier_sources>` (WebP 480/960/1600)

## Arborescence (adresses de l'ancien WordPress conservées)
| Page | Adresse |
|---|---|
| Accueil | `/` |
| Vitres & baies vitrées (+ Velux, verrières, volets) | `/service/fenetres-chassis/` |
| Vérandas | `/service/verandas/` |
| Vitrines & locaux pro | `/service/vitrines-de-commerce/` |
| Toiture (nouveau) | `/service/nettoyage-de-toiture/` |
| Façades (refait) | `/service/nettoyage-des-facades-et-bardages/` |
| Terrasses & garde-corps | `/service/terrasses/` |
| Fin de chantier | `/service/nettoyage-fin-de-chantier/` |
| Avant état des lieux | `/service/nettoyage-avant-etat-des-lieux/` |
| 9 pages ville | `/nettoyage-de-vitres-<ville>/` |
| Réalisations, À propos, Contact, Blog (3 articles), Mentions légales (nouvelle), Confidentialité, Merci | |

Redirections 301 (`.htaccess`) : doublons `laveur-de-vitres-aix-en-provence` et `laveur-de-vitres-pertuis`, Velux / verrières → vitres,
garde-corps → terrasses, `/service_cat/*`, `/project/*`, `/testimonial/`, `/contact/`, les 3 articles vides de 2025.

## À fournir avant la mise en ligne (lignes masquées tant que vides, dans `src/data.py`)
1. `MEDIATEUR` : médiateur de la consommation (obligatoire).
2. `RNE` : numéro d'immatriculation ; `TVA` : numéro ou « TVA non applicable, art. 293 B du CGI ».
3. Boîte qui reçoit les demandes : `contact@noveoclean.fr` est-elle relevée ? (`src/contact.php`).
4. Accès LWS (FTP/SSH) et Cloudflare : SSL en « Full (strict) », SPF de LWS sur noveoclean.fr (aucun SPF aujourd'hui, DMARC en quarantaine), téléphone de l'hébergeur pour les mentions légales.
5. Toiture : hydrofuge en option et nettoyage basse pression = méthode CleanScale, à faire confirmer par Frédéric.
6. Photos toiture/façade de Frédéric : en attendant, photos Cleanibat signalées « Photos d'illustration », sans légende avant/après.
7. Avis 4 étoiles : nom relevé sur Google le 15/12 « Eric D. », l'ancien widget du site disait « Thierry Perez ». Vérifier sur la fiche.
8. Bandeau cookies (Consent Mode) à ajouter en même temps que GTM.

`contact.php` n'a pas pu être exécuté en local (pas de PHP sur le Mac) : test réel à faire chez LWS (envoi avec photos, CSV, ?erreur=).

## Mise en ligne (étape 2)
1. GTM : renseigner `GTM_ID` dans `src/data.py`, régénérer.
2. Déploiement : workflow FTP/SSH vers LWS (à brancher quand les accès sont là), `python3 build.py` puis envoi de `dist/`.
3. Tester le formulaire (réception, photos jointes, CSV hors dossier public), Search Console : renvoyer `sitemap.xml`.
