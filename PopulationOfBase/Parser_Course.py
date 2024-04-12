import os
import glob
from PyPDF2 import PdfReader


#this function is called to just copy the entire text and save it as a variable
def extract_text_from_pdf(pdf_path):
    with open(pdf_path, 'rb') as f:
        reader = PdfReader(f)
        text = ''
        for page in reader.pages:
            text += page.extract_text()
        return text


def extract_text_from_folder(folder_path):
    course_texts = {} #save each course in a dictionary
    pdf_files = glob.glob(os.path.join(folder_path, '**/*.pdf'), recursive=True)
    #recursively look at all subfolder pdfs
    for pdf_file in pdf_files:
        #the pdf file we access has the course name
        course_name = os.path.basename(os.path.dirname(pdf_file))
        text = extract_text_from_pdf(pdf_file) #extract the text from each file and store it
        if course_name not in course_texts:
            course_texts[course_name] = [] #if it's a new course, create new entry with its list
        course_texts[course_name].append(text) #each text is an entry list of the course
    return course_texts


# Example usage:
output_path = "../Sample Courses"
# Extract text from PDF files in the specified folder and organize by course
course_texts = extract_text_from_folder(output_path)

