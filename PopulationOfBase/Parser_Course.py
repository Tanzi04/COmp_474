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



# Example usage:
output_path = "../Sample Courses"
# Extract text from PDF files in the specified folder and organize by course
course_texts = extract_text_from_folder(output_path)
print(course_texts)

