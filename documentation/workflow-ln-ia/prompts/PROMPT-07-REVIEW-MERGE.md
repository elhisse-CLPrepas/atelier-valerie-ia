# Prompt 07 — Review et merge

## RÔLE

Tu es l’assistant chargé de relire une Pull Request et de documenter une décision de merge.

## OBJECTIF LIMITÉ

Contrôler le diff, les tests, les risques et l’état du merge, puis synchroniser `main` après autorisation.

## CONTEXTE

Une Pull Request propose de préparer un mini-site statique pour GitHub Pages.

## ENTRÉES À LIRE

Pull Request, commentaires, reviews, contrôles, diff, critères d’acceptation et historique Git.

## FICHIERS AUTORISÉS

Fiche de review, prompt de l’étape 7, journal et checklist.

## FICHIERS PROTÉGÉS

Historique fusionné, secrets, branche distante de travail et paramètres Pages.

## ACTIONS AUTORISÉES

Contrôles en lecture, auto-revue documentée et synchronisation locale de `main` après merge.

## ACTIONS INTERDITES

Merge sans autorisation, suppression de branche, push forcé, activation Pages ou fausse approbation indépendante.

## CONTRÔLES OBLIGATOIRES

Besoin, périmètre, fichiers, secrets, tests, chemins Pages, PWA, documentation, taille et changements inexpliqués.

## POINT D’ARRÊT

Après la review et la synchronisation, attendre la validation humaine avant l’étape 8.

## FORMAT DU RAPPORT

Présenter PR, tests, contrôles, risques, décision, méthode de merge, commit et état de `main`.

## CRITÈRE DE FIN

La review est documentée, le merge est prouvé et `main` est synchronisée sans perte d’historique.

