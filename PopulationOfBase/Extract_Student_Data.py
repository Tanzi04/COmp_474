# This file needs to extract the data from the Sample Student Data CSV.
# NOTE: We will not use the ontology we have defined for students at this stage, we will slightly modify
# the extraction so that it matches the project description



#there must be issues with the csv formatting**********************************
import csv
import os
from rdflib import Graph, Literal, Namespace, RDF, URIRef


downloads_path = '../Sample Student Data'  # Links to the folder in the project to store everything regarding the csv
file_name = 'Student_Samples.csv'

#Construct paths
file_path = os.path.join(downloads_path, file_name)

# Define namespaces
ex = Namespace("http://example.org/")
ex_data = Namespace("http://example.org/data/")

# Initialize RDF graph
g = Graph()

# Bind namespaces
g.bind("ex", ex)
g.bind("exdata", ex_data)

# Read the CSV file and convert to triples
with open(file_path, newline='', encoding='utf-8') as csvfile:
    reader = csv.DictReader(csvfile)
    for row in reader:
        student_name = row['NAME']
        student_id = row['ID']
        student_email = row['EMAIL']
        completed_courses = row['COMPLETED'].split(', ')
        grades = row['GRADES'].split(', ')
        retaken_course = row['RETAKEN']
        competencies = row['COMPETENCIES'].split(', ')

        # Student URI
        student_uri = URIRef(ex_data + student_id)

        # Add triples for student
        g.add((student_uri, RDF.type, ex.Student))
        g.add((student_uri, ex.name, Literal(student_name)))
        g.add((student_uri, ex.id, Literal(student_id)))
        g.add((student_uri, ex.email, Literal(student_email)))

        # Add triples for completed courses and grades
        for course, grade in zip(completed_courses, grades):
            course_uri = URIRef(ex_data + course)
            g.add((student_uri, ex.completedCourse, course_uri))
            g.add((course_uri, RDF.type, ex.CompletedCourse))
            g.add((course_uri, ex.gradeAchieved, Literal(grade)))

        # Add triple for retaken course
        if retaken_course:
            retaken_course_uri = URIRef(ex_data + retaken_course)
            g.add((student_uri, ex.retakenCourse, retaken_course_uri))
            g.add((retaken_course_uri, RDF.type, ex.RetakenCourse))

        # Add triples for competencies
        for competency in competencies:
            competency_uri = URIRef(ex_data + competency)
            g.add((student_uri, ex.competency, competency_uri))
            g.add((competency_uri, RDF.type, ex.Competency))

# Serialize and save the RDF data
output_path = 'TTL File Folder/student_data.ttl'
g.serialize(output_path, format="turtle")

print(f"RDF data written to {output_path}")
