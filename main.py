class Person:
    # moved population attr to School class to encapsulate population to a single school instance
    # when an object is instantiated it gets two attributes, name and age passed as arguments
    def __init__(self, name, age):
        self.name= name
        self.age= age

    # when called on an object, this method prints an introduction statement
    def introduce(self):
        print(f"Hi, I'm {self.name} and I'm {self.age} years old.")

    @classmethod
    def get_population(cls):
        return cls.population
    

class Student(Person):
    #initiates a student object by inheriting the person attributes and adding a unique student_id attribute
    def __init__(self, name, age, student_id):
        super().__init__(name, age)
        self.student_id = student_id
        
    #prints out the statement when called on a studen
    def study(self):
        print(f"{self.name} is studying.")
    
    # checks whether the student is an adult or not
    @staticmethod
    def is_adult(age):
        if (age >= 18 ):
            return True
        else:
            return False
        
    @classmethod # alternative constructor
    def from_string(cls, data_string):
        name, age, id = data_string.split(",")
        return cls(name, age, id)
    


class Teacher(Person):
    # initiates a Teacher object, inheriting attributes from Person and adding a subject attribute
    def __init__(self, name, age, subject):
        super().__init__(name, age)
        self.subject = subject

    def teach (self):
        print(f"{self.name} is teaching {self.subject}")

class School:
   
    def __init__(self):
       self.members = []
       self.population = 0 # population attribute for class
    
    def add_student(self, name, age, student_id): # adds a student to the members list
        self.members.append(Student(name, age, student_id))
        self.population += 1
      
      
    def add_teacher(self, name, age, subject): # adds a teacher to the members list
        self.members.append(Teacher(name, age, subject ))
        self.population += 1

moringa = School()

moringa.add_student("Edwin", 30, 1)
moringa.add_student("Shantelle", 21, 2)
moringa.add_student("Moses", 25,3)
moringa.add_student("Alex", 24,4)
moringa.add_student("Wambui", 24, 5)
moringa.add_student("Dennis", 27,6)
moringa.add_teacher("Navis",19 ,1)

print(moringa.population)

for p in moringa.members:
    p.introduce()
     


"""
School-----------------
    list (Teachers and Students)
    func add_student
    func add_teacher


moringa = School()
add_student
add_teacher

for person in moringa:
    person.introduce()
"""

