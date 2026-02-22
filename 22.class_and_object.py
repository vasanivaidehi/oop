class Student:
    def __init__(self,stud_id,stud_nm,marks):
        self.id=stud_id
        self.name=stud_nm
        self.marks=marks
     
    def average(self):
        return sum(self.marks)/len(self.marks)
    
    def student_detail(self):
        print(self.id)
        print(self.name)
        print(self.marks)
        print(self.average())
    
Student1=Student(1,'vaidehi',[50,40,60,70,80,90])
Student1.student_detail()