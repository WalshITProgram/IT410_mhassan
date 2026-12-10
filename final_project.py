# IT 410 Final Project - College Records
# Gathers information about students and instructors, validates every entry,
# stores each person as a class instance and prints all records at the end.


class Validator:
    """Validates the information typed in by the user.
    Methods are listed alphabetically after the constructor."""

    def __init__(self):
        """Set up the characters that are not allowed in names and emails"""
        self.name_forbidden = '!"@#$%^&*()_=+,<>/?;:[]{}\\'
        self.email_forbidden = '!"\'#$%^&*()=+,<>/?;:[]{}\\'

    def __hasForbidden(self, value, forbidden):
        """Private: True if the value contains any forbidden character"""
        for character in value:
            if character in forbidden:
                return True
        return False

    def isValidEmail(self, email):
        """Email: no forbidden characters or spaces, mostly alphanumeric"""
        if self.__hasForbidden(email, self.email_forbidden) or " " in email:
            return False
        # Needs exactly one @ with something on both sides of it
        parts = email.split("@")
        if len(parts) != 2 or parts[0] == "" or parts[1] == "":
            return False
        # "Primarily" alphanumeric means more than half of the characters
        count = sum(character.isalnum() for character in email)
        return count > len(email) / 2

    def isValidID(self, id_number, max_digits):
        """ID: digits only and no longer than max_digits"""
        return (id_number.isascii() and id_number.isdigit()
                and len(id_number) <= max_digits)

    def isValidName(self, name):
        """Name: no forbidden characters, mostly upper/lower-case letters"""
        if self.__hasForbidden(name, self.name_forbidden):
            return False
        # Spaces are ignored when working out whether it is mostly letters
        characters = name.replace(" ", "")
        count = sum(character.isalpha() for character in characters)
        return count > len(characters) / 2

    def isValidRequired(self, value):
        """Required fields cannot be left blank"""
        return value != ""


class Person:
    """Parent class holding what students and instructors have in common"""

    def __init__(self, name, email):
        """Set the shared attributes"""
        self.name = name
        self.email = email

    def displayInformation(self):
        """Display the shared information"""
        print("Name: " + self.name)
        print("Email: " + self.email)


class Student(Person):
    """A student, inherits from Person"""

    def __init__(self, name, email, student_id, program):
        """Set shared attributes through the parent, then student ones"""
        super().__init__(name, email)
        self.student_id = student_id
        self.program = program

    def displayInformation(self):
        """Display all information for a student"""
        print("Type: Student")
        super().displayInformation()
        print("Student ID: " + self.student_id)
        print("Program of Study: " + self.program)


class Instructor(Person):
    """An instructor, inherits from Person"""

    def __init__(self, name, email, instructor_id, institution, degree):
        """Set shared attributes through the parent, then instructor ones"""
        super().__init__(name, email)
        self.instructor_id = instructor_id
        self.institution = institution
        self.degree = degree

    def displayInformation(self):
        """Display all information for an instructor"""
        print("Type: Instructor")
        super().displayInformation()
        print("Instructor ID: " + self.instructor_id)
        print("Last Institution Graduated From: " + self.institution)
        print("Highest Degree Earned: " + self.degree)


def get_input(prompt, is_valid, error_message):
    """Keep asking until the user enters a valid value"""
    while True:
        value = input(prompt).strip()
        if is_valid(value):
            return value
        print(error_message)


def main():
    """Collect any number of individuals, then print every record"""
    validator = Validator()
    college_records = []

    # Main loop: runs until the user types "done"
    while True:
        person_type = input("\nEnter 'student', 'instructor', or 'done': ").strip().lower()

        if person_type == "done":
            break
        if person_type not in ("student", "instructor"):
            print("Invalid choice. Please try again.")
            continue

        # Information collected for both types
        name = get_input("Name: ", validator.isValidName,
                         "Invalid name. Use mainly letters and no special symbols.")
        email = get_input("Email: ", validator.isValidEmail,
                          "Invalid email. Example: jsmith@school.edu")

        if person_type == "student":
            # Student-only information (ID up to 7 digits)
            student_id = get_input(
                "Student ID: ",
                lambda value: validator.isValidID(value, 7),
                "Invalid ID. Enter a number with 7 or fewer digits.")
            program = get_input("Program of study: ", validator.isValidRequired,
                                "Program of study is required.")
            college_records.append(Student(name, email, student_id, program))
        else:
            # Instructor-only information (ID up to 5 digits)
            instructor_id = get_input(
                "Instructor ID: ",
                lambda value: validator.isValidID(value, 5),
                "Invalid ID. Enter a number with 5 or fewer digits.")
            institution = get_input("Last institution graduated from: ",
                                    validator.isValidRequired,
                                    "Institution is required.")
            degree = get_input("Highest degree earned: ",
                               validator.isValidRequired,
                               "Degree is required.")
            college_records.append(
                Instructor(name, email, instructor_id, institution, degree))

        print("Record added.")

    # Print all entries in college_records
    print("\n===== College Records =====")
    if not college_records:
        print("No records were entered.")
    for record in college_records:
        print()
        record.displayInformation()


# Start the program
if __name__ == "__main__":
    main()
