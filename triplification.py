
import rdflib
from rdflib import Graph, Literal, RDF, URIRef, Namespace

def create_triples(course_data):
    # Create a Graph
    g = Graph()

    # Define Namespaces
    EX = Namespace("http://example.org/vocab/")
    FOAF = Namespace("http://xmlns.com/foaf/0.1/")
    VIVO = Namespace("http://vivoweb.org/ontology/core#")

    # Bind prefixes
    g.bind("ex", EX)
    g.bind("foaf", FOAF)
    g.bind("vivo", VIVO)

    # Convert course data to RDF triples
    for course in course_data:
        course_uri = URIRef(EX[course['CourseID']])
        g.add((course_uri, RDF.type, VIVO.Course))
        g.add((course_uri, EX.courseName, Literal(course['CourseName'])))
        g.add((course_uri, EX.courseNumber, Literal(course['CourseNumber'])))
        g.add((course_uri, EX.courseDescription, Literal(course['CourseDescription'])))
        if 'University' in course:
            university_uri = URIRef(EX[course['University']])
            g.add((course_uri, EX.offeredBy, university_uri))

    return g

# Example course data
courses = [
    {"CourseID": "COMP474", "CourseName": "Intelligent Systems", "CourseNumber": "474", "CourseDescription": "Knowledge representation and reasoning."},
    {"CourseID": "COMP307", "CourseName": "Web Development", "CourseNumber": "307", "CourseDescription": "Introduction to modern web development techniques.", "University": "McGillUniversity"}
]

# Create triples
rdf_graph = create_triples(courses)

# Serialize the graph in RDF/XML format
print(rdf_graph.serialize(format='xml').decode("utf-8"))

# Optionally, save to a file
with open('courses.rdf', 'wb') as f:
    f.write(rdf_graph.serialize(format='pretty-xml'))
