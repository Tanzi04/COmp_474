import csv
from rdflib import Graph, Literal, Namespace, RDF

# Define Namespaces
ex = Namespace("http://example.org/vocab/")
rdf = Namespace("http://www.w3.org/1999/02/22-rdf-syntax-ns#")

# Initialize a Graph
g = Graph()

# Bind the EX namespace
g.bind("ex", ex)

# Updated path to the CSV file for Windows, with correct encoding assumption
csv_file_path = r'C:\Users\yvichivy\roboprof\COMP_474_Roboprof\concordia_courses.csv'

# Read the CSV file and convert each row to RDF, assuming 'utf-16' encoding
with open(csv_file_path, newline='', encoding='utf-16') as csvfile:
    reader = csv.DictReader(csvfile)
    for row in reader:
        # Adjust the following according to your actual CSV structure
        course_uri = ex[row['Course ID']]
        
        # Add RDF type (class) for the course
        g.add((course_uri, RDF.type, ex.Course))
        
        # Add course ID and description with correct properties
        g.add((course_uri, ex.courseId, Literal(row['Course ID'])))
        description = row.get('Descr', '')
        if description:
            g.add((course_uri, ex.description, Literal(description)))

# Serialize and save the RDF data
turtle_data = g.serialize(format="turtle")
#replace by personal path
output_path = r'C:\Users\yvichivy\roboprof\COMP_474_Roboprof\concordia_courses.ttl'
with open(output_path, 'w', encoding='utf-8') as f:
    f.write(turtle_data)
