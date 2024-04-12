import os
import glob
from PyPDF2 import PdfReader
import spacy


# ===================================
# This segment here will extract and store the pdfs in text formats
# ====================================


# this function is called to just copy the entire text and save it as a variable
def extract_text_from_pdf(pdf_path):
    with open(pdf_path, 'rb') as f:
        reader = PdfReader(f)
        text = ''
        for page in reader.pages:
            text += page.extract_text()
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
# The function here is to link the entities
# =============================================

# This will be called everytime an extraction is happening
def spacy_entity_extractor(text):
    doc_to_process = nlp(text)
    entities = []
    for entity in doc_to_process.ents:
        entities.append((entity.text, entity.label_))
    return entities


def link_creation(course_texts):
    entity_links = {}
    for course, lectures in course_texts.items():
        for lecture_number, text in lectures.items():
            # Perform entity recognition on the text to identify entities
            entities = spacy_entity_extractor(text)
            # Iterate over recognized entities and attempt to link them to Wikidata
            for entity_text, entity_label in entities:
                # Query Wikidata for entity linking
                wikidata_results = nlp(entity_text)
                # Extract Wikidata attributes from the recognized entity
                kb_qid = wikidata_results.ents[0]._.get('kb_qid') if wikidata_results.ents else None
                url_wikidata = wikidata_results.ents[0]._.get('url_wikidata') if wikidata_results.ents else None
                nerd_score = wikidata_results.ents[0]._.get('nerd_score') if wikidata_results.ents else None
                # Store the entity link if available
                if kb_qid:
                    # Create a key for the course and lecture to maintain the structure
                    key = f"{course} - {lecture_number}"
                    # Store the entity link in the data structure
                    if key not in entity_links:
                        entity_links[key] = []
                    entity_links[key].append((entity_text, entity_label, kb_qid, url_wikidata, nerd_score))
    return entity_links



output_path = "../Sample Courses"
# Extract text from PDF files in the specified folder and organize by course
course_texts = extract_text_from_folder(output_path)
# print(course_texts) #print just to visualize

print("texts extracted, moving to linkage")

#TEST TO DEMONSTRATE PERFORMANCE
# sample_course_texts = {
#     "COEN 432": {
#         "Lecture 1": "Victor Hugo and Honoré de Balzac are French writers who lived in Paris.",
#         "Lecture 2": "Albert Einstein and Isaac Newton were famous physicists.",
#     },
#     "COEN 433": {
#         "Lecture 1": "Mona Lisa is a famous painting by Leonardo da Vinci.",
#         "Lecture 2": "Beethoven and Mozart were renowned composers.",
#     }
# }

# create the linkage with wikidata
nlp = spacy.load('en_core_web_sm')  # load the npl model
nlp.add_pipe('entityfishing')  # tell it to sort for dbpedia links

entity_links = {}
entity_links = link_creation(course_texts)
print(entity_links)
