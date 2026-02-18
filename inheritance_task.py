
class Course:
    name = "Fundamentals of Computer Science"
    contact_website = "www.hyperiondev.com"

    def contact_details(self):
        print("PLease contact us by visiting", self.contact_website)

    def head_office_location(self):
        print("Head office location: Cape Town")

#subclass inheritance

class OOPCourse(Course):
    def __init__(self):
        self.description = "OOP Fundamentals"
        self.trainer = "Mr Anon A. Mouse"

    def trainer_details(self):
        print(f"This course is about {self.description}.")
        print(f"Trainer: {self.trainer}")

    def show_course_id(self):
        print("Course ID: #12345")

#program execution

course_1 = OOPCourse()
course_1.contact_details()
course_1.trainer_details()
course_1.show_course_id()

#code made using PyCharm which aids in Syntax prediction and correction
