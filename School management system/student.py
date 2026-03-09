import json 
def student_id_menu():
   print("For primary students, there id should be in the following format: \n" 
          "Year 1 ====== AA with their student number \n" 
          "Year 2 ====== AB with their student number \n" 
          "Year 3 ====== AC with their student number \n" 
          "Year 4 ====== AD with their student number \n" 
          "Year 5 ====== AE with their student number \n" 
          "Year 6 ====== AF with their student number \n" 
          )      
       
   print ( "For secondary students, their id should be in the following format: \n "
          "Year 7 ====== SA with their student number\n" 
           " Year 8 ====== SB with their student number\n" 
           " Year 9 ====== SC with their student number\n" 
           "Year 10 ====== SD with their student number\n" 
         )
   print("For high school students, their id should be in the following format: \n" 
          "Year 11 ====== ZA with their student number\n"
          "Year 12 ====== ZB with their student number\n"
          "Year 13 ====== ZC with their student number\n")  
def add_student():    
        student_number = int(input("Enter the number of student you want to add: ")) 
        if student_number == 1 :
           student_name = input("Enter student's name: ")       
           student_id_menu()       
           student_id = input("Enter student ID: ")
           student_subjects = {}
           subjects = input("Enter subjects: ")
           student_subjects["Subjects"] = subjects.split(",")
           student_class = input("Enter student  year: ")
           student_info = {}
           new_students = {
                'name': student_name,
                'id'  : student_id,
                'class': student_class,
                'subjects': student_subjects
             }
           try:         
               with open ("Students.json","a") as students:
                json.dump( new_students,students, indent=4)
           except  (FileNotFoundError,json.JSONDecodeError):
               print("Database is empty")
                         
        else:
              for i in range (student_number):
                   student_name = input(f"Enter student number {i+1}'s name: ")       
                   student_id_menu()       
                   student_id = input(f"Enter student number {i+1}'s ID: ")
                   student_subjects = {}
                   subjects = input("Enter subjects: ")
                   student_subjects["Subjects"] = subjects.split(",")
                   student_class = input(f"Enter student number {i+1}'s  year: ")
                   new_student = {
                'name': student_name,
                'id'  : student_id,
                'class': student_class,
                'subjects': student_subjects
             }         
                   with open ("Students.json","r") as students:
                    data= json.load(students)
                    with open("Students.json","a") as students:
                     json.dump(data, students, indent=4)
                     
def view_students():
   with open ("Students.json","r") as students:
             student= json.load(students)
             print(student)      
add_student()

 