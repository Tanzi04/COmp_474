#This file needs to pull data from both courses inside  *Sample Courses*  and sort the URIs to something automatic

import os
import csv
from rdflib import Graph, Namespace, Literal
from rdflib.namespace import RDF


downloads_path_csv = '../Files Extracted'  # Links to the folder in the project to store everything regarding the csv
file_name_csv = 'merged_file.csv'

downloads_path_vocab = '../TTL File Folder'
file_name_vocab = 'vocabulary_updated.ttl'

#Construct paths
file_path_csv = os.path.join(downloads_path_csv, file_name_csv)
file_path_vocab = os.path.join(downloads_path_vocab, file_name_vocab)


# Define your custom namespace
FOCU = Namespace("http://focu.io/schema#")

# Load the TTL file into an RDF graph
g = Graph()
g.parse(file_path_vocab, format="turtle")

# Create a new RDF graph to store the extracted information
extracted_graph = Graph()

extracted_graph.bind("focu", FOCU)
# Read CSV file and process each line
with open(file_path_csv, newline='', encoding='utf-8-sig') as csvfile:
    reader = csv.DictReader(csvfile)
    for row in reader:
        # Extract values from CSV row
        course_id = row['Course ID']
        subject = row['Subject']
        catalog = row['Catalog']
        long_title = row['Long Title']
        class_units = row['Class Units']
        component_code = row['Component Code']
        component_descr = row['Component Descr']
        pre_requisite_descr = row['Pre Requisite Description']
        career = row['Career']
        equivalent_courses = row['Equivalent Courses']
        descr = row['Descr']

        # Check if the course already exists in the RDF graph
        course_uri = FOCU[f"{subject}_{catalog}"]
        if (course_uri, RDF.type, FOCU.Course) in g:
            # Course already exists, skip adding it to the extracted graph
            continue

        # Add extracted information to the new RDF graph
        extracted_graph.add((course_uri, RDF.type, FOCU.Course))
        extracted_graph.add((course_uri, FOCU.courseName, Literal(long_title)))
        extracted_graph.add((course_uri, FOCU.courseSubject, Literal(subject)))
        extracted_graph.add((course_uri, FOCU.courseNumber, Literal(catalog)))
        extracted_graph.add((course_uri, FOCU.courseCredits, Literal(class_units)))
        extracted_graph.add((course_uri, FOCU.courseDescription, Literal(descr)))

# Serialize the extracted graph to a new TTL file
turtle_data = extracted_graph.serialize(format="turtle").decode('utf-8')

delivery_path = '../TTL File Folder'
delivery_name = 'extracted_courses.ttl'
output_path = os.path.join(delivery_path, delivery_name)

with open(output_path, 'w', encoding='utf-8') as f:
    f.write(turtle_data)

