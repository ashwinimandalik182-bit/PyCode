# Concept:
# Create a class with attributes _name, _roll_no, and _marks.
# Provide and methods with validation (e.g., marks cannot be
# negative, roll number has to be between 1 & 100 & name cannot be empty).

class Student:

    def __init__(self, name, roll_no, marks):
        self.__name = name
        self.__roll_no = roll_no
        self.__marks = marks

    # Getter Methods
    def get_name(self):
        return self.__name

    def get_roll_no(self):
        return self.__roll_no

    def get_marks(self):
        return self.__marks

    # Setter Methods
    def set_name(self, name):
        if name:
            self.__name = name
            print("Name Updated Successfully")
        else:
            print("Invalid Name")

    def set_roll_no(self, roll_no):
        if 1 <= roll_no <= 100:
            self.__roll_no = roll_no
            print("Roll Number Updated Successfully")
        else:
            print("Invalid Roll Number")

    def set_marks(self, marks):
        if marks >= 0:
            self.__marks = marks
            print("Marks Updated Successfully")
        else:
            print("Invalid Marks")


# Object Creation
s1 = Student("Ashwini", 10, 85)

# Display Details
print("Name:", s1.get_name())
print("Roll No:", s1.get_roll_no())
print("Marks:", s1.get_marks())

# Update Details
s1.set_name("Ashwini Mandlik")
s1.set_roll_no(50)
s1.set_marks(95)

# Display Updated Details
print("\nUpdated Student Details")
print("Name:", s1.get_name())
print("Roll No:", s1.get_roll_no())
print("Marks:", s1.get_marks())

# Invalid Values
s1.set_name("")
s1.set_roll_no(150)
s1.set_marks(-10)