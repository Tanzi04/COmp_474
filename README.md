

# Studybot Project

## Overview
Studybot is an intelligent chatbot that uses a knowledge graph and natural language processing to answer university course-related questions.

## Folder Structure
- `preprocessing/`: Contains all RDF/TTL files storing the knowledge graph data about universities and courses , located on the recovered branch
- `src/`: Contains all source code for the project.
  - `chatbot/`: Rasa-based chatbot implementation.
    - `actions.py`: Custom actions for the chatbot.
    - `config.yml`: Configuration settings for the Rasa NLU and Core.
    - `domain.yml`: Defines the chatbot domain including intents, entities, slots, and actions.
    - `data/`: Contains training data for NLU and stories for the Core.
      - `nlu.yml`: Training examples for natural language understanding.
      - `stories.yml`: User conversation paths for training the dialogue management model.
    - `credentials.yml`: Details of integrations such as Slack, Facebook Messenger, etc.
    - `endpoints.yml`: Configurations for external services like action server and tracker store.
  - `entity_linking/`: Scripts for entity linking and triple creation.
    - `linking_code.py`: Links text entities to corresponding DBpedia or Wikidata entries.
  - `triplification/`: Script to generate RDF triples from structured data.
    - `generate_triples.py`: Converts structured data into RDF format using predefined mappings.
- `queries/`: SPARQL queries and their results.
  - `sparql_queries.txt`: List of SPARQL queries used in the project.
  - `query_results.txt`: Results of the executed SPARQL queries.
- `scripts/`: Utility scripts for managing the DBpedia Spotlight server.
  - `server_1_extract_en.sh`: Script to extract DBpedia Spotlight English model.
  - `server_2_init.sh`: Script to initialize the DBpedia Spotlight server.
  - `server_3_test.sh`: Script to test the DBpedia Spotlight server.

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
