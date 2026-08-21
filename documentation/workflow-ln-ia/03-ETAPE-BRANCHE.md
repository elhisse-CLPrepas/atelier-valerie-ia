# Étape 3 — Branche

**Séances concernées :** 22 et 23 — Agir localement et comprendre le workflow  
**Statut :** CONTRÔLÉ

## Objectif

Créer une ligne de travail identifiable afin de préparer la publication sans mélanger les changements avec la branche principale.

## Entrées nécessaires

- diagnostic validé ;
- étape 1 validée ;
- cadrage de l’étape 2 validé ;
- autorisation humaine de préparation Git locale.

## Action attendue

Contrôler la racine et l’état Git, puis créer la branche `publication/preparer-github-pages` depuis `main`.

## Fichiers autorisés

- documents du workflow déjà créés ;
- aucune source du site à cette étape.

## Fichiers protégés

- historique existant ;
- branche `main` ;
- dépôt GitHub source ;
- fichiers du mini-site jusqu’à l’autorisation de l’étape 4.

## Outil principal

Git local.

## Rôle de Git

Isoler les changements à venir et conserver la branche principale dans son état initial.

## Rôle de GitHub

Aucun rôle actif à cette étape. Aucun push, branche distante, issue ou Pull Request n’a été créé.

## Assistance possible de Codex

- vérifier la racine ;
- lire l’état et l’historique ;
- créer la branche autorisée ;
- consigner les preuves.

## Décision humaine

L’utilisateur a validé l’étape 2 et autorisé la préparation Git locale.

## Commandes exécutées

```powershell
git rev-parse --show-toplevel
git status --short
git branch --show-current
git remote -v
git log --oneline -5
git switch -c publication/preparer-github-pages
```

Les commandes ont été exécutées avec une exception locale `safe.directory` limitée à cette invocation, sans modifier la configuration Git globale.

## Résultat observé

- Racine Git : dossier du mini-site.
- Branche de départ : `main`.
- Branche de travail : `publication/preparer-github-pages`.
- Commit d’amorçage : NON NÉCESSAIRE.
- Historique initial : `69e50b5 Initial publication-ready mini-site`.
- Modifications présentes : uniquement `documentation/`, créée pendant les étapes 1 à 3.
- `.gitignore` : absent ; création autorisée et prévue à l’étape 4.
- Action distante : NON EXÉCUTÉE.

## Contrôle effectué

La branche active est `publication/preparer-github-pages`. La branche a été créée sans commit, sans push et sans modification de l’historique.

## Preuve conservée

Sortie de `git status --short --branch` et présente fiche.

## Erreur ou confusion rencontrée

Une première commande de lecture a échoué à cause d’un caractère d’apostrophe interprété par PowerShell. Elle n’a produit aucune modification. Le contrôle a été relancé avec succès.

## Prochaine action

Étape 3 validée. Réaliser les modifications locales autorisées de l’étape 4.
