# Étape 6 — Push et Pull Request

**Séances concernées :** 23 et 24  
**Statut :** EN COURS

## Objectif

Relier le dépôt GitHub cible, transmettre les branches contrôlées et ouvrir une Pull Request traçable.

## Entrées nécessaires

- étape 5 validée ;
- commit local `c3fe459` ;
- dépôt public `elhisse-CLPrepas/atelier-valerie-ia` ;
- autorisation explicite de liaison, push et Pull Request.

## Action attendue

Préserver la provenance du dépôt source, ajouter le dépôt cible comme `origin`, pousser `main` et la branche de travail, créer l’issue et ouvrir une Pull Request en brouillon.

## Fichiers autorisés

Présente fiche, modèle de Pull Request, prompt de l’étape 6, journal et checklist.

## Fichiers protégés

Historique existant, branches distantes sans rapport, secrets et paramètres GitHub Pages.

## Outil principal

Git et GitHub CLI.

## Rôle de Git

Transmettre les deux branches sans forçage et suivre leurs branches distantes correspondantes.

## Rôle de GitHub

Héberger le dépôt public, l’issue de cadrage et la proposition de changement avant review.

## Assistance possible de Codex

Contrôler l’identité, le dépôt et l’historique ; gérer les remotes ; pousser ; créer l’issue et la Pull Request ; conserver les URL.

## Décision humaine

L’utilisateur a écrit : « J’AUTORISE LA LIAISON DU DÉPÔT, LE PUSH ET LA PULL REQUEST. »

## Commandes proposées

```powershell
git remote rename origin source-valerie
git remote add origin https://github.com/elhisse-CLPrepas/atelier-valerie-ia.git
git push -u origin main
git push -u origin publication/preparer-github-pages
gh issue create --repo elhisse-CLPrepas/atelier-valerie-ia
gh pr create --draft --base main --head publication/preparer-github-pages
```

## Résultat observé

À compléter après les actions distantes.

## Contrôle effectué

Avant action : compte `elhisse-CLPrepas`, dépôt public existant et vide, historique local contrôlé, aucun secret détecté.

## Preuve conservée

À compléter avec les URL du dépôt, de l’issue et de la Pull Request.

## Erreur ou confusion rencontrée

Aucune erreur bloquante avant action.

## Prochaine action

Exécuter les actions autorisées, contrôler les branches distantes puis attendre la validation de l’étape 6 avant la review.

