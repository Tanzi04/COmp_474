import os
import glob
from PyPDF2 import PdfReader
import spacy
from spacy.matcher import Matcher


# ===================================
# This segment here will extract and store the pdfs in text formats
# ====================================

# Helper function which should help us get rid of random terms
def clean_text(text):
    strings_to_remove = [r"\n\u "]
    for string in strings_to_remove:
        text = text.replace(string, "")
    return text


# this function is called to just copy the entire text and save it as a variable
def extract_text_from_pdf(pdf_path):
    with open(pdf_path, 'rb') as f:
        reader = PdfReader(f)
        text = ''
        for page in reader.pages:
            text += page.extract_text()
        text = clean_text(text)
        return text


def extract_text_from_folder(folder_path):
    course_data = {}
    for root, dirs, files in os.walk(folder_path):
        # Skip the 'Lectures' folder
        if 'Lectures' in root:
            continue
        # Extract course name from the current directory
        course_name = os.path.basename(root)
        lecture_data = {}
        lectures_folder = os.path.join(root, 'Lectures')
        # Check if 'Lectures' folder exists
        if os.path.exists(lectures_folder):
            for pdf_file in glob.glob(os.path.join(lectures_folder, '*.pdf')):
                lecture_number = os.path.splitext(os.path.basename(pdf_file))[0]
                text = extract_text_from_pdf(pdf_file)
                lecture_data[lecture_number] = text
        course_data[course_name] = lecture_data
    return course_data


# =============================================
# These functions here are to link the entities
# =============================================

# This will be called everytime an extraction is happening
def spacy_entity_extractor(text, matcher):
    doc_to_process = nlp(text)
    entities = []
    # Apply the custom matcher to identify potential topics
    matches = matcher(doc_to_process)
    for match_id, start, end in matches:
        span = doc_to_process[start:end]  # Matched text
        entities.append((span.text, "COURSE_TOPIC"))  # Add label and text

    # previous implementation, can stay on and will adapt based on algorithm performance
    # for entity in doc_to_process.ents:
    #     # Filter based on POS tags (adjust as needed)
    #     valid_pos_tags = ["PROPN"]  # Proper nouns and some common nouns with proper names
    #     entity_tokens = [token for token in entity if token.pos_ in valid_pos_tags]
    #     if entity_tokens:
    #         entity_text = " ".join(token.text for token in entity_tokens)
    #         entities.append((entity_text, entity.label_))
    return entities


def link_creation(course_texts, matcher):
    entity_links = {}
    for course, lectures in course_texts.items():
        for lecture_number, text in lectures.items():
            # Perform entity recognition on the text to identify entities
            entities = spacy_entity_extractor(text, matcher)
            # Iterate over recognized entities and attempt to link them to Wikidata
            for entity_text, entity_label in entities:
                # Query Wikidata for entity linking
                wikidata_results = nlp(entity_text)
                # Extract Wikidata attributes from the recognized entity
                kb_qid = wikidata_results.ents[0]._.get('kb_qid') if wikidata_results.ents else None
                url_wikidata = wikidata_results.ents[0]._.get('url_wikidata') if wikidata_results.ents else None
                nerd_score = wikidata_results.ents[0]._.get('nerd_score') if wikidata_results.ents else None
                # store the entity link if available
                if kb_qid:
                    # create a key for the course and lecture to maintain the structure
                    key = f"{course} - {lecture_number}"
                    # store the entity link in the data structure
                    if key not in entity_links:
                        entity_links[key] = []
                    entity_links[key].append((entity_text, entity_label, kb_qid, url_wikidata, nerd_score))
    return entity_links


output_path = "../Sample Courses"
# Extract text from PDF files in the specified folder and organize by course
course_texts = extract_text_from_folder(output_path)
#print(course_texts)  # print just to visualize

print("texts extracted, moving to linkage")

# TEST TO DEMONSTRATE PERFORMANCE
sample_course_texts = {
    "COEN 432": {
        "Lecture 1": "Victor Hugo and Honoré de Balzac are French writers who lived in Paris and trained an artificial intelligence model.",
        "Lecture 2": "Albert Einstein and Isaac Newton were famous engineers.",
    },
    "COEN 433": {
        "Lecture 1": "Mona Lisa is a famous painting by Leonardo da Vinci.",
        "Lecture 2": "Beethoven and Mozart were renowned composers.",
    }
}

# create the linkage with wikidata
nlp = spacy.load('en_core_web_sm')  # load the npl model
nlp.add_pipe('entityfishing')  # tell it to sort for dbpedia links

#creating a custom matcher hoping to capsure the elements we need
matcher = Matcher(nlp.vocab)
pattern = [{"POS": "NOUN"}, {"POS": "NOUN"}, {"LEMMA": "Machine*"}, {"LEMMA": "Learn*"}]  # Example: Noun phrase with two nouns
matcher.add("COURSE_TOPIC", [pattern])

entity_links = {}
entity_links = link_creation(sample_course_texts, matcher)
print(entity_links)
