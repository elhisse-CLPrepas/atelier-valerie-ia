# Étape 4 — Produire et tester

**Séance concernée :** 22 — Action locale contrôlée  
**Statut :** CONTRÔLÉ

## Objectif

Adapter le mini-site à la démonstration de la séance 24, sans publication distante, puis vérifier son fonctionnement local.

## Entrées nécessaires

- étapes 1 à 3 validées ;
- périmètre de l’étape 2 ;
- lien WhatsApp My-Community-IA ;
- prompt maître standard du workflow LN-IA ;
- mini-site V2 existant.

## Action attendue

Créer l’affiche, l’intégrer au site, ajouter les deux accès WhatsApp 3D, actualiser le README et le précache PWA, puis exécuter les tests locaux.

## Fichiers autorisés

`README.md`, `index.html`, `css/styles.css`, `service-worker.js`, `.gitignore`, `.nojekyll`, l’affiche créée et la documentation du workflow.

## Fichiers protégés

Historique Git, branche `main`, dépôt source, icônes PWA et fichiers sans rapport avec la mission.

## Outil principal

Codex pour les modifications et contrôles ; ImageGen pour l’affiche raster.

## Rôle de Git

Afficher précisément les changements non commités sur la branche de travail.

## Rôle de GitHub

Aucun changement distant à cette étape.

## Assistance possible de Codex

- génération et retouche ciblée de l’affiche ;
- intégration HTML/CSS accessible ;
- mise à jour de la stratégie de cache ;
- contrôles de syntaxe, données, chemins et serveur HTTP.

## Décision humaine

L’utilisateur a validé l’étape 3 et autorisé les modifications locales de l’étape 4.

## Commandes proposées et exécutées

- contrôle de syntaxe avec `node --check` ;
- validation JSON avec PowerShell ;
- recherche des références locales ;
- serveur `python -m http.server 8765 --bind 127.0.0.1` ;
- requêtes HTTP locales avec `Invoke-WebRequest` ;
- lecture de `git status` sans indexation.

## Résultat observé

### Changements réalisés

- README réécrit pour la séance 24 et le dépôt cible ;
- affiche `assets/images/workflow-ln-ia-s21-s24.png` créée avec ImageGen puis retouchée pour afficher « Git trace » ;
- section `#workflow` ajoutée avec texte alternatif et légende ;
- navigation bureau et mobile reliée à la section workflow ;
- lien WhatsApp ajouté dans le bloc d’ouverture et dans le footer ;
- effet 3D, flash lumineux, focus visible et réduction des animations ajoutés en CSS ;
- données JSON principales et de secours synchronisées ;
- cache PWA incrémenté de `v1` à `v2` et affiche ajoutée au précache ;
- planche Canva `1.png`, marquée « à supprimer », retirée du précache et laissée hors de la page ;
- `.gitignore` et `.nojekyll` ajoutés.
- correction de l’issue : Module 1 PDF de six pages créé sous `output/pdf/` avec logo, visuels, mots qui affaiblissent, formulations qui renforcent, exercice et prise de conscience ;
- bouton final relié au téléchargement du PDF et ressource ajoutée au précache PWA ;
- script reproductible conservé sous `scripts/generate-module1-pdf.py`.

### Tests réussis

- syntaxe de `app.js` et `service-worker.js` valide ;
- JSON externe et JSON de secours valides, six éléments et contenu identique ;
- deux occurrences exactes du lien WhatsApp dans la page ;
- toutes les ressources locales référencées existent ;
- toutes les ressources du précache existent ;
- accueil, CSS, JavaScript, JSON, manifeste, service worker, page hors connexion, icônes et affiche répondent en HTTP `200`.

### Tests non exécutés

- rendu visuel aux largeurs 320, 390, 768 et 1280 pixels ;
- console du navigateur ;
- installation PWA et scénario hors connexion réel.

Le navigateur contrôlable n’était pas disponible dans la session. Ces tests ne sont donc pas présentés comme réussis.

## Contrôle effectué

Contrôles statiques et HTTP : RÉUSSIS.  
Contrôle visuel et PWA dans un navigateur : NON TESTÉ.

## Preuve conservée

Présente fiche, fichier de l’affiche dans le projet, résultats de commandes et état Git de la branche de travail.

## Erreur ou confusion rencontrée

Deux commandes ont dû être corrigées : une expression PowerShell mal échappée et un premier patch trop large. Aucun de ces échecs n’a modifié ou endommagé le projet.

## Prochaine action

Étape 4 validée par l’utilisateur. Préparer le commit contrôlé de l’étape 5.
