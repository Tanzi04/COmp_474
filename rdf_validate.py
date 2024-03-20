from rdflib import Graph

def validate_rdf_syntax(file_path):
    g = Graph()
    try:
        g.parse(file_path, format='turtle')
        print("Syntax validation successful. The RDF data is well-formed.")
    except Exception as e:
        print(f"Syntax validation failed: {e}")
#This needs to be adjusted to match the user pc path
turtle_file_path = r'C:\Users\yvichivy\roboprof\COMP_474_Roboprof\concordia_courses.ttl'
validate_rdf_syntax(turtle_file_path)
