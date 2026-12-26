# Contrôle de dossiers clients avec n8n et une IA locale

Un client écrit pour une aide à la rénovation énergétique. Ce workflow lit sa demande, vérifie que le dossier est complet et, s'il manque quelque chose, prépare un brouillon de relance qu'une personne valide.

![Workflow n8n](captures/1_workflow_n8n.jpg)

## Le principe : l'IA lit, les règles décident

| Étape | Qui s'en charge | Pourquoi |
|---|---|---|
| Lire un message libre et en sortir le nom, le téléphone, l'adresse et le type de travaux | une IA (`llama3.2:3b` avec Ollama) | elle comprend un texte écrit n'importe comment |
| Décider si le dossier est complet | des règles fixes (nœud Code) | le résultat est toujours le même et peut être vérifié |
| Envoyer la relance | une personne | rien ne part tout seul |

Tout tourne **sur l'ordinateur** : aucune donnée client n'est envoyée à un service extérieur.

## Le parcours d'une demande

1. **Réception** : `POST /webhook/controle-dossier` avec le texte et le nom des pièces jointes.
2. **Extraction** par l'IA au format JSON, avec la consigne de ne rien inventer.
3. **Contrôle** des champs et des pièces obligatoires (devis, avis d'imposition).
4. **Réponse** : statut, éléments manquants et brouillon de relance, avec `a_valider_par_un_humain: true`.
5. **Journal** : chaque contrôle est gardé dans un fichier, qui alimente le tableau de bord.

![Tableau de bord](captures/2_tableau_de_bord.png)

## Tests

Six demandes fictives sont envoyées au workflow et comparées au résultat attendu (`tests/cas.json`). Résultat du 02/12/2026 : **6 sur 6**.

| Demande | Résultat attendu |
|---|---|
| Pompe à chaleur, avis d'imposition absent | incomplet |
| Isolation des combles, tout fourni | complet |
| Rénovation d'ampleur, sans téléphone ni devis | incomplet |
| Fenêtres, tout fourni | complet |
| Chauffe-eau, sans adresse ni pièces | incomplet |
| Demande vague | incomplet, sans rien inventer |

Tous les noms, adresses et numéros sont inventés. Le temps gagné affiché dans le tableau de bord repose sur une hypothèse de 5 minutes par dossier, pas sur une mesure.

## Lancer le projet

Il faut [n8n](https://n8n.io) (testé avec la version 2.50) et [Ollama](https://ollama.com).

```bash
ollama pull llama3.2:3b
```

1. Placer le dossier dans `C:/n8n-controle-dossiers`, ou changer ce chemin dans le nœud 6 du workflow.
2. Autoriser n8n à écrire dans le dossier `suivi`, puis le démarrer (PowerShell) :

```powershell
$env:N8N_RESTRICT_FILE_ACCESS_TO="C:/n8n-controle-dossiers/suivi"; n8n start
```

3. Ouvrir http://localhost:5678, importer `workflow_controle_dossier.json` et publier le workflow.
4. Lancer les tests, puis créer le tableau de bord :

```bash
python lancer_tests.py
python tableau_de_bord.py
```

## Problèmes rencontrés

- **Connexion refusée à Ollama** : n8n appelait `localhost`, traduit en adresse IPv6, alors qu'Ollama n'écoute qu'en IPv4. Solution : `127.0.0.1`.
- **Workflow qui ne changeait pas** après un import en ligne de commande : il faut le republier et redémarrer n8n.

## Suite possible

- Recevoir les demandes directement depuis une boîte mail.
- Lire le contenu des pièces jointes, et pas seulement leur nom.

## Auteur

Gabriel Ngono, élève ingénieur à l'ESEO. [LinkedIn](https://www.linkedin.com/in/gabriel-ngono)
