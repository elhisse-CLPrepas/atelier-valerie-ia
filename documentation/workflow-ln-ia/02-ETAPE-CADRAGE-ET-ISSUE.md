# Étape 2 — Cadrage et issue

**Séance concernée :** 21 — Organiser et cadrer  
**Statut :** CONTRÔLÉ

## Objectif

Définir le périmètre, les exclusions, les critères d’acceptation, les tests et les preuves avant toute modification du mini-site.

## Titre de l’issue locale

`Préparer la démonstration WhatsApp et le workflow LN-IA pour GitHub Pages`

## Contexte

Le mini-site V2 de Mme Valérie est une PWA statique déjà publiée depuis un dépôt source. La séance 24 doit montrer comment organiser une amélioration, la tracer avec Git, la partager sur un nouveau dépôt et la publier avec GitHub Pages.

## Périmètre autorisé

- actualiser le README principal ;
- intégrer un accès WhatsApp vers My-Community-IA au début et au footer ;
- créer une animation visuelle 3D accessible et compatible avec la réduction des animations ;
- créer une affiche du workflow LN-IA des séances 21 à 24 ;
- publier cette affiche dans une section pertinente du mini-site ;
- replacer les affiches existantes dans les sections cohérentes sans supprimer les originaux ;
- synchroniser les données JSON principales et de secours ;
- ajouter `.gitignore` et `.nojekyll` ;
- mettre à jour le service worker et sa version de cache pour les nouvelles ressources ;
- corriger l’issue en créant un Module 1 PDF de démonstration centré sur la prise de conscience et le poids des mots ;
- créer la documentation et les preuves du workflow ;
- tester localement avant toute publication.

## Fichiers autorisés

- `README.md`
- `index.html`
- `css/styles.css`
- `js/app.js`, seulement si nécessaire à l’interaction demandée
- `data/data.json`, seulement pour synchroniser la donnée de secours
- `service-worker.js`
- `manifest.webmanifest`, seulement si une correction vérifiée est nécessaire
- `assets/images/` pour les affiches publiées
- `.gitignore`
- `.nojekyll`
- `documentation/workflow-ln-ia/`

## Fichiers protégés

- fichiers `.git/` internes ;
- historique existant ;
- icônes PWA, sauf anomalie prouvée ;
- contenus pédagogiques sans rapport avec la mission ;
- dépôt source de Mme Valérie ;
- tout fichier utilisateur extérieur à la racine du mini-site.

## Données à exclure

- mots de passe, clés, jetons et fichiers `.env` ;
- chemins personnels locaux ;
- listes nominatives et coordonnées privées ;
- captures d’écran contenant des informations de compte ;
- archives, sauvegardes, journaux et fichiers temporaires ;
- métadonnées privées non nécessaires à la démonstration.

## Critères d’acceptation

- [ ] `index.html` reste à la racine de publication.
- [ ] Le site fonctionne avec un serveur HTTP local.
- [ ] Tous les chemins fonctionnent sous `/atelier-valerie-ia/`.
- [ ] Aucun secret ni fichier personnel n’est publié.
- [ ] Le README décrit le projet, la démonstration, les tests et l’URL Pages.
- [ ] Une affiche lisible explique le workflow LN-IA des séances 21 à 24.
- [ ] L’affiche du workflow est intégrée au mini-site et mise en cache par la PWA.
- [ ] Les affiches existantes sont placées dans des sections cohérentes.
- [ ] Un lien WhatsApp visible au début ouvre My-Community-IA dans un nouvel onglet.
- [ ] Un second lien WhatsApp visible dans le footer ouvre la même destination.
- [ ] Les deux liens ont un libellé accessible et une animation 3D non bloquante.
- [ ] L’animation respecte `prefers-reduced-motion`.
- [ ] Les données JSON principales et de secours affichent le même contenu.
- [ ] Le bouton final met réellement à disposition le Module 1 PDF.
- [ ] Le PDF contient six pages lisibles, des visuels, des reformulations et un exercice de prise de conscience.
- [ ] Le manifeste, le service worker et la page hors connexion restent fonctionnels.
- [ ] Le dépôt cible contient uniquement les fichiers contrôlés.
- [ ] GitHub Pages utilise `main` et `/(root)`.
- [ ] Le lien final répond en HTTPS.
- [ ] Le rendu principal est vérifié sur mobile.

## Tests prévus

1. Contrôle de syntaxe JavaScript et validation JSON.
2. Vérification automatique de toutes les ressources locales référencées.
3. Serveur HTTP local et contrôle des réponses essentielles.
4. Vérification des ancres, du lien WhatsApp et des attributs d’accessibilité.
5. Contrôle responsive aux largeurs 320, 390, 768 et 1280 pixels lorsqu’un navigateur contrôlable est disponible.
6. Contrôle du manifeste, des icônes, de la portée et du cache PWA.
7. Recherche de secrets, chemins locaux, liens HTTP et fichiers inutiles.
8. Relecture de `git diff` avant indexation et de `git diff --cached` avant commit.
9. Après publication : contrôle HTTPS, ressources, mobile et PWA sur l’URL réelle.

## Preuves prévues

- état Git avant et après chaque étape ;
- liste exacte des fichiers modifiés ;
- résultats des tests locaux ;
- identifiants des commits ;
- URL du dépôt, de la Pull Request et de GitHub Pages ;
- affiche du workflow enregistrée dans le projet ;
- rapport final et journal de décisions.

## Issue GitHub

**Statut : NON EXÉCUTÉE.** Une fiche locale joue le rôle d’issue à cette étape. La création d’une issue GitHub sera proposée après vérification du dépôt distant et autorisation de l’étape 6.

## Décisions humaines attendues

- confirmer ce périmètre ;
- autoriser ensuite la préparation Git locale ;
- conserver la décision finale de publication publique pour l’étape 8.

## Prochaine action

Étape 2 validée. Contrôler à nouveau la racine et l’état Git, puis créer la branche `publication/preparer-github-pages` à l’étape 3.
