# Studybot Project

## Overview
Studybot is an intelligent chatbot that uses a knowledge graph and natural language processing to answer university course-related questions.

## Folder Structure
- `preprocessing/`: Contains all RDF/TTL files storing the knowledge graph data about universities and courses.
- `src/`: Contains all source code for the project.
  - `chatbot/`: Rasa-based chatbot implementation.
  - `entity_linking/`: Scripts for entity linking and triple creation.
  - `triplification/`: Script to generate RDF triples from structured data.
- `queries/`: SPARQL queries and their results.
- `scripts/`: Utility scripts for managing the DBpedia Spotlight server.

## Setup and Execution
### Preprocessing Data
1. Navigate to `preprocessing/`.
2. Use the files `university_data.ttl` and `course_data.ttl` to prepare the RDF triples.

### Generating Triples
1. Navigate to `src/triplification/`.
2. Run `python generate_triples.py` to generate the RDF triples from preprocessing data.

### Running the Chatbot
1. Ensure Rasa is installed: `pip install rasa`
2. Navigate to `src/chatbot/`.
3. Train the model using `rasa train`.
4. Start the action server using `rasa run actions`.
5. In another terminal, launch the chatbot with `rasa shell`.

### Entity Linking
1. Navigate to `src/entity_linking/`.
2. Execute `python linking_code.py` to perform entity linking and filtering.

## Entity Linking and Topic Creation
Scripts in `src/entity_linking/` link entities from text to the knowledge base and create topic triples based on these entities.

## Queries
SPARQL queries are located in `queries/sparql_queries.txt`, with their outputs in `queries/query_results.txt`.

## Running DBPedia Spotlight Server
Refer to the `scripts/` directory for scripts to manage the DBPedia Spotlight server.
