# Étape 6 — Push et Pull Request

**Séances concernées :** 23 et 24  
**Statut :** CONTRÔLÉ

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

- URL du dépôt : `https://github.com/elhisse-CLPrepas/atelier-valerie-ia`
- Remote `origin` : dépôt cible `elhisse-CLPrepas/atelier-valerie-ia`
- Remote `source-valerie` : dépôt source préservé
- Branche `main` : poussée et suivie sur `origin/main`
- Branche de travail : poussée et suivie sur `origin/publication/preparer-github-pages`
- Issue : `https://github.com/elhisse-CLPrepas/atelier-valerie-ia/issues/1`
- Pull Request en brouillon : `https://github.com/elhisse-CLPrepas/atelier-valerie-ia/pull/2`
- Commits présentés : `c3fe459` et `41c1adf`

## Contrôle effectué

Avant action : compte `elhisse-CLPrepas`, dépôt public existant et vide, historique local contrôlé, aucun secret détecté.

## Preuve conservée

URL du dépôt, URL de l’issue, URL de la Pull Request et suivis de branches consignés dans cette fiche.

## Erreur ou confusion rencontrée

Aucune erreur bloquante avant action.

## Prochaine action

Contrôler la Pull Request distante puis attendre la validation humaine de l’étape 6 avant la review.
