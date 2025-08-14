class Student:
    college_name="itechcollege"
    def __init__(self,name,marks):
        self.name = name
        self.marks = marks
        print("printing your marks database")
    def welcome(self):
        print("welcome to our college")
    def get_avg(self):
        sum=0
        for val in self.marks:
            sum+=val
            print("your average is",sum/len(self.marks))

s1=Student("John",[24,80,92,92,92,67,86])
print(s1.name,s1.college_name)
s1.get_avg()
s1.welcome()


