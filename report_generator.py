#a simple student report
def simple_student_report():
   
 name = str(input("Enter student name: "))
 Backend = int(input("Enter Backend marks: "))
 Frontend = int(input("Enter Frontend marks: "))
 Design = int(input("Enter Design marks: "))

#Use a function to calculate the average.
 def average_mark(backend_marks,frontend_marks,design_marks):
    
    return (backend_marks+frontend_marks+design_marks)/3   
 average_score = average_mark(Backend, Frontend, Design)
# #Use a function to get the grade.
 def grades(scores):
    if scores >= 80:
      grade = "A"
    elif scores >= 70:
      grade = "B"
    elif scores >= 60:
      grade = "C"
    elif scores >= 50:
      grade = "D"
    elif scores < 50:
      grade = "E"

    return grade

 average_grade = grades(average_score)

#Use a function to create a student report dictionary.
 def student_report(name,backend_marks,frontend_marks,design_marks,scores,grade):
   return{
    "name" : name,
    "Backend":backend_marks,
    "Frontend":frontend_marks,
    "Design" : design_marks,
    "average":int(scores),
    "grade": grade
    }

 report = student_report(name, Backend, Frontend, Design, average_score,average_grade)
 print(report)


simple_student_report()




    
    


    
