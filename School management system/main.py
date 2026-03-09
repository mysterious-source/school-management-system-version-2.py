print("Welcome to the school management system")
print("This system helps manage students, teachers, grades and reports")
print("If you want to exit, just enter exit below else write continue to continue")
answer_1 = input("Enter: ")
while answer_1.lower() != "exit":
     print("1- Student management")
     print("2- Teacher management")
     choice = input("Enter your choice: ")
     if choice == "1":
        print("Welcome to student management section")
        print("1-Add student")
        print("2-View students")
        student_choice = input("Enter your choice: ")
        if student_choice == "1":
           from student import add_student
        elif student_choice == "2":
           from student import  view_students
     elif choice == "2":
        print("Welcome to teacher ,management section")
        print("1-Add teacher")
        print("2-View teachers")
        teacher_choice = input("Enter your choice: ")
        if teacher_choice == "1":
           from teachers import add_teacher
        elif teacher_choice == "2":
           from teachers import view_teachers
        else:
          print("Invalid choice,please try again")       
     else:
        print("Invalid choice,please try again") 
        
