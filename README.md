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

## À confirmer avec Frédéric avant la mise en ligne
1. Adresse du siège pour les mentions légales (la fiche Google affiche 1 rue Maurice Michel, Aix ; domiciliation ailleurs ?).
2. Boîte qui reçoit les demandes : `contact@noveoclean.fr` est-elle bien relevée ? (sinon frederic.peres51@…)
3. Médiateur de la consommation (obligatoire, à ajouter aux mentions légales).
4. Hébergeur : le site actuel est chez **LWS** derrière Cloudflare (pas AWS). Accès FTP/SSH LWS à demander.
5. Photos toiture/façade : ce sont des photos Cleanibat/Refreshome en attendant les siennes.
6. Crédit d'impôt : affiché uniquement pour le nettoyage de vitres des particuliers (avance immédiate Urssaf, confirmée par les avis).

## Mise en ligne (étape 2)
1. GTM : renseigner `GTM_ID` dans `src/data.py`, régénérer.
2. Déploiement : workflow FTP/SSH vers LWS (à brancher quand les accès sont là), `python3 build.py` puis envoi de `dist/`.
3. Tester le formulaire (réception, photos jointes, CSV hors dossier public), Search Console : renvoyer `sitemap.xml`.
