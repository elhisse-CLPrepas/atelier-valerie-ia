# Les mots qui ouvrent les portes

Mini-site pédagogique consacré à l’expression orale, enrichi pendant la séance 24 du Challenge 100 Jours — LAB-NUMÉRIQUE-IA.

## Démonstration de la séance 24

Le projet montre le passage d’un dossier local à un site public contrôlé :

1. organiser l’idée et cadrer la mission ;
2. produire et tester localement ;
3. versionner avec Git et partager avec GitHub ;
4. relire, publier avec GitHub Pages et conserver les preuves.

Une affiche du workflow LN-IA est intégrée directement dans la page. Deux boutons permettent également de rejoindre le groupe WhatsApp **My-Community-IA**.

## Fonctionnalités

- présentation d’une formation en 15 modules ;
- checklist et flashcards chargées depuis un fichier JSON ;
- données intégrées de secours ;
- navigation responsive et utilisable au clavier ;
- affiche visuelle du workflow des séances 21 à 24 ;
- galerie des deux affiches repères de la séance 24 ;
- accès WhatsApp animé en 3D au début et au pied de page ;
- Module 1 de démonstration disponible en PDF ;
- manifeste, service worker et page hors connexion.

## Structure

```text
.
├── index.html
├── offline.html
├── manifest.webmanifest
├── service-worker.js
├── css/styles.css
├── js/app.js
├── data/data.json
├── assets/
│   ├── icons/
│   └── images/
└── documentation/workflow-ln-ia/
```

## Tester localement

Depuis la racine du mini-site :

```powershell
python -m http.server 8000
```

Ouvrir ensuite `http://localhost:8000/` et `http://localhost:8000/controle-avant-pwa.html`.

Le protocole HTTP local est nécessaire pour tester correctement le chargement JSON et le service worker.

## Module 1 de démonstration

[Télécharger « Les mots qui pèsent - Prise de conscience »](./output/pdf/module-1-les-mots-qui-pesent-demo-ln-ia.pdf)

Ce document de six pages présente des mots qui affaiblissent ou renforcent un message, des reformulations avant/après, un exercice de prise de conscience et l’affiche du workflow LN-IA. Il est fourni uniquement pour la démonstration pédagogique de la séance 24.

## Publication GitHub

- Dépôt : <https://github.com/elhisse-CLPrepas/atelier-valerie-ia>
- Source Pages prévue : branche `main`, dossier `/(root)`
- Site publié : <https://elhisse-clprepas.github.io/atelier-valerie-ia/>

La publication GitHub Pages depuis `main / (root)` a été vérifiée en HTTPS le 21 août 2026.

## WhatsApp

Groupe communautaire : [Rejoindre My-Community-IA](https://chat.whatsapp.com/L900Zbek15j3tBtkJnpKaI)

Le lien est public dans le site. L’administrateur du groupe conserve le contrôle des admissions et des règles de communauté.

## PWA et limites

- Le site est une PWA statique sans backend ni base de données serveur.
- GitHub Pages convient à cette architecture.
- Le fonctionnement hors connexion dépend d’une première visite en ligne réussie.
- Le Module 1 proposé est un document pédagogique de démonstration, et non une formation commerciale complète.
- L’installation PWA, le rendu mobile et le comportement hors connexion doivent être confirmés dans un navigateur compatible.

## Crédits et contexte

- Projet pédagogique : Mme Valérie
- Accompagnement : Challenge 100 Jours — LAB-NUMÉRIQUE-IA
- Workflow : séances 21 à 24
- Démonstration : vendredi 21 août 2026
