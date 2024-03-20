
#This class will be called in a list of objects holding crucial information about it:

# 1. Course name (e.g., “Intelligent Systems”)
# 2. Course subject (e.g., “COMP”, “SOEN”)
# 3. Course number (e.g., “474”)
# 4. Course credits
# 5. Course description (e.g., “Knowledge representation and reasoning. Uncertainty and conflict
# resolution . . . ”)
# 6. A link (rdfs:seeAlso) to a webpage with the course information, if available.
# 7. Course outline, if available.
class Course:
    def __init__(self, name, subject, number, credits, description, link, outline):
        self._name = name
        self._subject = subject
        self._number = number
        self._credits - credits
        self._description = description
        self._link = link
        self._outline = outline
