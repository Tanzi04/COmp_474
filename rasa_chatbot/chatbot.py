from rasa_sdk import Action, Tracker
from rasa_sdk.executor import CollectingDispatcher

class ActionProvideCourseDetails(Action):
    def name(self):
        return "action_provide_course_details"

    def run(self, dispatcher, tracker, domain):
        course_code = tracker.get_slot("course_code")
        # Sample static response, replace with actual RDF query
        if course_code == "CHEM205":
            response = "CHEM205: General Chemistry. Prerequisites: None for this course specifically, but avoid if previously taken CHEM206, CHEM212, etc."
        else:
            response = "Course details not found."
        dispatcher.utter_message(text=response)
        return []

class ActionProvideStudentInfo(Action):
    def name(self):
        return "action_provide_student_info"

    def run(self, dispatcher, tracker, domain):
        student_email = tracker.get_slot("student_email")
        # Sample static response, replace with actual RDF query
        if student_email == "Savvas@gmail.com":
            response = "Student: Savvas X, taking courses ELEC311, Intelligent Systems, etc."
        else:
            response = "Student information not found."
        dispatcher.utter_message(text=response)
        return []
