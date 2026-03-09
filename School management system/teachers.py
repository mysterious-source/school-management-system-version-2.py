import json
def add_teacher():    
        teacher_number = int(input("Enter the number of teacher you want to add: ")) 
        if teacher_number == 1 :
           teacher_name = input("Enter teacher's name: ")           
           teacher_id = input("Enter teacher ID: ")
           teacher_subject = input("Enter teacher subject: ")
           teacher_classes = {}
           classes = input("Enter subjects: ")
           teacher_classes["classes"] = classes.split(",")
                   
           new_teacher = {
                'name': teacher_name,
                'id'  : teacher_id,
                'class':teacher_classes,           
}
           try:         
               with open ("Teachers.json","a") as students:
                json.dump( new_teacher,students, indent=4)
           except  (FileNotFoundError,json.JSONDecodeError):
               print("Database is empty")
                         
        else:
              for i in range (teacher_number):
                   teacher_name = input(f"Enter student number {i+1}'s name: ")      
                   teacher_id = input(f"Enter student number {i+1}'s ID: ")
                   teacher_classes = {}
                   classes = input("Enter subjects: ")
                   teacher_classes["classes"] = classes.split(",")
                   
                   new_teacher = {
                'name': teacher_name,
                'id'  : teacher_id,
                'class':teacher_classes,
             }         
                   with open ("Teachers.json","r") as students:
                    data= json.load(students)
                    with open("Teacher.json","a") as students:
                     json.dump(data, students, indent=4)
                     
def view_teachers():
   with open ("Teachers.json","r") as students:
             student= json.load(students)
             print(student)      
add_teacher()
 