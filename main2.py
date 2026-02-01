#ask the user for list one
names=input("Please enter students' names separated by commas:")
scores=input("Enter their scores separated by a comma:")
#convert the user inputs to lists
names_list=names.split(",")
scores_list=scores.split(",")
#combine the lists
student_list=zip(names_list,scores_list)
#display the student details
print("Student Details:")
for name,mark in student_list:
    print("Name:",name.strip(),"| Mark:",mark.strip())