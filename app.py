# constructor for student class
class Student:
  def __init__(self,name,age,rollno):
    self.name=name
    self.age=age
    self.rollno=rollno
# displaying the each student Details
  def display_studentinfo(self):
    print(f"Name:{self.name} Age:{self.age} Rollno:{self.rollno}")


class StudentTasks:
  def __init__(self):
    self.students_list = []
  def add_student(self, student_obj):
    self.students_list.append(student_obj)
    print("Student Added Successfully")
    print("-"*40)

  def display_studentslist(self):
    if not self.students_list:
      print("Currently there are no students added, please add to view.")
    else:
      print("Students List:")
      print("-"*40)
      for student in self.students_list:
        student.display_studentinfo()
      print("-"*40)

  def delete_student(self, rollno):
    initial_len = len(self.students_list)
    self.students_list = [student for student in self.students_list if student.rollno != rollno]
    if len(self.students_list) < initial_len:
      print("Student deleted successfully")
      print("-"*40)
    else:
      print("Rollno doesn't exist")
      print("-"*40)

  def update_student(self):
    if not self.students_list:
      print("Currently there are no students added to update.")
      print("-"*40)
      return

    print("Enter what to update:")
    print("1.Name\n2.Age\n3.Rollno")
    option=int(input("Enter an option to proceed:"))
    expected_rollno=int(input("Enter the rollno of the student to update:"))
    Flag=False

    for student in self.students_list:
      if student.rollno == expected_rollno:
        if option == 1:
          updated_name = input("Please Enter the new name: ")
          student.name = updated_name
          print("Name updated successfully")
          Flag = True
          break
        elif option == 2:
          updated_age = int(input("Please Enter the new age: "))
          student.age = updated_age
          print("Age updated successfully")
          Flag = True
          break
        elif option == 3:
          updated_rollno = int(input("Enter the new rollno: "))
          student.rollno = updated_rollno
          print("Rollno updated successfully")
          Flag = True
          break
        else:
          print("Invalid update option.")
          Flag = True
          break

    if not Flag:
      print("Rollno doesn't exist")
    print("-"*40)
# main method to display the tasks of student
import sys
print("Welcome to Student Management portal")
student_manager = StudentTasks()
while True:
  print("Enter the option you want to perform Task")
  print("1.Add Student\n2.Display students list\n3.update student\n4.DeleteStudent")
  choice=int(input("Enter an option to proceed:    "))
  if(choice==1):
    name=input("Enter the name of the Student: ")
    age=int(input("Enter the age of the Student: "))
    rollno=int(input("Enter the rollno of the Student"))
    student1=Student(name,age,rollno)
    student_manager.add_student(student1)
  elif(choice==2):
    student_manager.display_studentslist()
  elif(choice==3):
    student_manager.update_student()
  elif(choice==4):
    rollno_to_delete = int(input("Please Enter the rollno of the student to delete: "))
    student_manager.delete_student(rollno_to_delete)
  elif(choice==5):
    sys.exit()
  else:
    print("Invalid choice. Please try again.")
