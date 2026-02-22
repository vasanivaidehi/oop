class Student:
    def __init__(self,stud_name,stud_city):
        self.name=stud_name
        self.city=stud_city

class child(Student):
    def __init__(self,stud_name,stud_city,stud_id):
        super().__init__(stud_name,stud_city)
        self.id=stud_id

    def display(self):
        print(f"student name is {self.name}. my city is {self.city}. my id is {self.id}.")
        

child1=child("vaidehi","rajkot",1)

child1.display()