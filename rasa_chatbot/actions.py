from rasa_sdk import Action, Tracker
from rasa_sdk.executor import CollectingDispatcher

# Example utility function for querying RDF data
def query_rdf(query):
    # Placeholder for querying RDF data, e.g., via SPARQL
    return "Mock data based on query: " + query

class ActionListCoursesByUniversity(Action):
    def name(self):
        return "action_list_courses_by_university"

    def run(self, dispatcher, tracker, domain):
        university = tracker.get_slot("university")
        # Example query, replace with actual RDF/SPARQL query
        query = f"SELECT ?course WHERE {{ ?course <isOfferedBy> {university} }}"
        result = query_rdf(query)
        dispatcher.utter_message(text=f"Courses offered by {university}: {result}")
        return []

class ActionCourseCredits(Action):
    def name(self):
        return "action_course_credits"

    def run(self, dispatcher, tracker, domain):
        course = tracker.get_slot("course")
        number = tracker.get_slot("number")
        # Example query, replace with actual RDF/SPARQL query
        query = f"SELECT ?credits WHERE {{ <{course} {number}> <hasCredits> ?credits }}"
        credits = query_rdf(query)
        dispatcher.utter_message(text=f"{course} {number} is worth {credits} credits.")
        return []

class ActionLectureContentDetails(Action):
    def name(self):
        return "action_lecture_content_details"

    def run(self, dispatcher, tracker, domain):
        course = tracker.get_slot("course")
        lecture_number = tracker.get_slot("lecture_number")
        # Example query, replace with actual RDF/SPARQL query
        query = f"SELECT ?content WHERE {{ <{course}> <hasLecture> {lecture_number} <hasContent> ?content }}"
        content_details = query_rdf(query)
        dispatcher.utter_message(text=f"Content for lecture {lecture_number} in {course}: {content_details}")
        return []

class ActionStudentsCompletedCourse(Action):
    def name(self):
        return "action_students_completed_course"

    def run(self, dispatcher, tracker, domain):
        course = tracker.get_slot("course")
        number = tracker.get_slot("number")
        # Example query, replace with actual RDF/SPARQL query
        query = f"SELECT ?student WHERE {{ ?student <hasCompleted> <{course} {number}> }}"
        students = query_rdf(query)
        dispatcher.utter_message(text=f"Students who have completed {course} {number}: {students}")
        return []

# Add additional actions as needed for other queries
