# Étape 5 — Commit

**Séances concernées :** 22 et 23 — Trace locale et compréhension de l’historique  
**Statut :** CONTRÔLÉ

## Objectif

Enregistrer une intention cohérente après relecture des changements et des tests.

## Entrées nécessaires

Étape 4 validée, branche de travail active, résultats des tests locaux et liste exacte des fichiers modifiés ou créés.

## Action attendue

Contrôler, indexer explicitement, relire l’index puis créer un commit local unique.

## Fichiers autorisés

README, HTML, CSS, service worker, configuration GitHub Pages, affiche, PDF, script reproductible et documentation des étapes 1 à 5.

## Fichiers protégés

Historique antérieur, branche `main`, remotes Git et fichiers hors mission.

## Outil principal

Git local.

## Rôle de Git

Créer une trace immuable et compréhensible de la préparation de la démonstration.

## Rôle de GitHub

Aucun rôle actif. Un commit local ne publie rien.

## Assistance possible de Codex

Inventorier, contrôler les secrets, indexer des chemins explicites, relire le diff indexé et proposer le message de commit.

## Décision humaine

L’utilisateur a validé l’étape 4 et autorisé la préparation du commit de l’étape 5.

## Commandes proposées

```powershell
git status --short
git diff --stat
git diff --check
git add -- CHEMINS_VALIDES
git diff --cached --stat
git diff --cached
git commit -m "feat: préparer la démonstration LN-IA pour GitHub Pages"
```

## Résultat observé avant indexation

- branche : `publication/preparer-github-pages` ;
- aucune suppression ;
- aucun secret détecté ;
- aucun nouveau fichier supérieur à 5 Mo ;
- diff sans erreur d’espace ;
- avertissements de conversion LF/CRLF uniquement, sans altération de contenu.

## Contrôle effectué

Inventaire, sécurité, indexation explicite et diff indexé contrôlés. Le commit local est autorisé avec le message documenté ci-dessus.

## Preuve conservée

Liste des fichiers, diff statique, contrôle des secrets et présente fiche.

## Erreur ou confusion rencontrée

Aucune erreur bloquante.

## Prochaine action

Créer le commit local puis relever son identifiant dans le rapport de l’étape 5. Attendre ensuite l’autorisation humaine avant toute action distante.
