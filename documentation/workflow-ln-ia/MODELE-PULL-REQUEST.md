# Préparer la démonstration LN-IA pour GitHub Pages

Closes #1

## Objectif

Publier une version pédagogique du mini-site de Mme Valérie pour la démonstration de la séance 24.

## Changements

- README actualisé ;
- affiche du workflow LN-IA intégrée à la page ;
- deux accès WhatsApp 3D vers My-Community-IA ;
- Module 1 PDF de démonstration téléchargeable ;
- données de secours synchronisées ;
- cache PWA mis à jour ;
- `.gitignore`, `.nojekyll` et documentation des étapes 1 à 6 ajoutés.

## Tests réalisés

- syntaxe JavaScript contrôlée ;
- JSON principal et de secours identiques ;
- ressources locales et précache vérifiés ;
- serveur HTTP local : accueil, CSS, JavaScript, JSON, manifeste, service worker, affiche et PDF en HTTP 200 ;
- PDF de six pages rendu et contrôlé visuellement ;
- recherche de secrets réussie.

## Tests restant à confirmer

- rendu responsive dans un navigateur aux largeurs prévues ;
- console navigateur ;
- installation et scénario hors connexion PWA ;
- test du site après publication GitHub Pages.

## Risques connus

- le lien WhatsApp est public ;
- plusieurs images et le PDF augmentent le poids du précache ;
- GitHub Pages n’est pas encore activé à cette étape.

## Checklist

- [x] besoin et périmètre respectés
- [x] aucun secret détecté
- [x] chemins relatifs compatibles GitHub Pages
- [x] README et documentation mis à jour
- [x] tests statiques et HTTP réussis
- [ ] review humaine de la Pull Request
- [ ] autorisation de merge
- [ ] activation et test de GitHub Pages
