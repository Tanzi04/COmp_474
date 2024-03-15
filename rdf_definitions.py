from rdflib import Graph, Namespace, RDF, RDFS
from rdflib.namespace import FOAF

g = Graph()

# Namespaces
EX = Namespace("http://example.org/vocab/")

# Define classes
g.add((EX.Course, RDFS.subClassOf, FOAF.Document))
g.add((EX.Lecture, RDFS.subClassOf, EX.Course))

# Subclass hierarchy for lecture content types
g.add((EX.Content, RDFS.subClassOf, RDFS.Literal))
g.add((EX.Slide, RDFS.subClassOf, EX.Content))
g.add((EX.Worksheet, RDFS.subClassOf, EX.Content))
g.add((EX.Reading, RDFS.subClassOf, EX.Content))
g.add((EX.OtherMaterial, RDFS.subClassOf, EX.Content))

# Serialization
print(g.serialize(format="turtle").decode("utf-8"))
