# Contrôle de dossiers clients avec une IA locale

Un client écrit pour demander une aide à la rénovation énergétique. L'outil lit son message, regarde s'il manque quelque chose au dossier et prépare un message de relance. Une personne le relit avant l'envoi.

![Les étapes dans n8n](captures/1_workflow_n8n.jpg)

## Comment ça marche

1. Le message du client arrive avec la liste de ses pièces jointes.
2. L'IA y cherche le nom, le téléphone, l'adresse et le type de travaux. Elle a pour consigne de ne rien inventer.
3. Des règles fixes vérifient que tout est là, y compris le devis et l'avis d'imposition.
4. S'il manque quelque chose, un brouillon de relance est prêt à être relu.
5. Le dossier s'ajoute au tableau de bord.

![Tableau de bord](captures/2_tableau_de_bord.png)

## Pourquoi l'IA ne décide pas

Elle est très pratique pour comprendre un message écrit n'importe comment. Mais pour dire si un dossier est complet, une règle donne toujours la même réponse et on peut la vérifier. L'IA s'arrête donc à la lecture.

Elle fonctionne en local, avec Llama 3.2 et Ollama. Les données des clients ne partent chez aucun service extérieur.

## Ce que ça donne

L'outil a reçu six demandes inventées. Certaines étaient complètes, d'autres sans téléphone, sans devis ou sans adresse, et une était très vague. Il a donné la bonne réponse pour les six, et n'a rien inventé pour la plus vague.

Le temps gagné affiché dans le tableau de bord est une estimation : il suppose 5 minutes par dossier.

## La suite

Pour l'instant, l'outil regarde seulement le nom des pièces jointes. J'aimerais qu'il lise aussi leur contenu, et qu'il reçoive les demandes directement depuis une boîte mail.

Fait avec n8n, Ollama, JavaScript et Python.

Gabriel Ngono, élève ingénieur à l'ESEO. Vous pouvez m'écrire sur [LinkedIn](https://www.linkedin.com/in/gabriel-ngono).
