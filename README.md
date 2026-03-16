# Documentation --- FastAPI Document Insight API

## Présentation

Cette application est une API backend développée avec FastAPI permettant
d'analyser automatiquement des documents professionnels via un modèle
LLM.

Elle extrait :

-   un résumé
-   les points clés
-   les actions à réaliser
-   les risques éventuels
-   le niveau de priorité

L'objectif est de démontrer une architecture backend moderne intégrant
l'IA générative dans un cas d'usage métier crédible.

------------------------------------------------------------------------

## Stack technique

-   Python 3.12
-   FastAPI
-   Pydantic
-   OpenAI API
-   Pytest
-   Docker

------------------------------------------------------------------------

## Structure du projet

``` bash
fastapi-document-insight-api/
├── app/
│   ├── api/routes/
│   ├── core/
│   ├── prompts/
│   ├── schemas/
│   ├── services/
│   └── main.py
├── tests/
├── Dockerfile
├── requirements.txt
├── .env.example
└── README.md
```

------------------------------------------------------------------------

## Fonctionnement global

### Endpoint principal

``` http
POST /api/v1/analyze
```

### Entrée attendue

``` json
{
  "text": "Bonjour, nous devons finaliser le dossier avant vendredi.",
  "document_type": "email",
  "language": "fr"
}
```

### Réponse attendue

``` json
{
  "summary": "Le document demande une finalisation avant vendredi.",
  "key_points": ["dossier à finaliser"],
  "action_items": ["envoyer le compte-rendu"],
  "risks": [],
  "priority": "medium"
}
```

------------------------------------------------------------------------

## Exécution locale

### Création environnement virtuel

``` bash
python -m venv .venv
source .venv/bin/activate
```

### Installation dépendances

``` bash
pip install -r requirements.txt
```

### Variables d'environnement

Créer un fichier `.env` :

``` env
OPENAI_API_KEY=your_openai_api_key
OPENAI_MODEL=gpt-4.1-mini
OPENAI_TIMEOUT=30
```

### Lancement API

``` bash
uvicorn app.main:app --reload
```

Swagger :

``` text
http://127.0.0.1:8000/docs
```

------------------------------------------------------------------------

## Tests

### Lancer les tests

``` bash
pytest -v
```

### Cas couverts

-   healthcheck
-   analyse OK
-   texte vide
-   document trop long
-   JSON LLM invalide
-   erreur provider mockée

------------------------------------------------------------------------

## Dockerisation

### Build image

``` bash
docker build -t fastapi-document-insight-api .
```

### Run container

``` bash
docker run --rm -p 8000:8000 --env-file .env fastapi-document-insight-api
```

------------------------------------------------------------------------

## Robustesse implémentée

-   exceptions custom
-   logs structurés
-   validation défensive
-   timeout provider
-   limitation taille document

------------------------------------------------------------------------

## Intérêt métier

Cette API peut servir de base pour :

-   analyse d'emails internes
-   résumé automatique de comptes-rendus
-   extraction d'actions métiers
-   pré-traitement documentaire avant RAG

------------------------------------------------------------------------

## Évolutions possibles

-   upload PDF
-   OCR
-   multi-documents
-   vectorisation
-   RAG
-   persistance base de données

