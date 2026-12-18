students = []

def add_student(name, marks):
    student = {"name": name, "marks": marks}
    students.append(student)
    print("added:", name)

def show_student():
    for s in students:
        print(s["name"], "_", s["marks"])

def save_students():
    file = open("students.txt", "w")
    for s in students:
        file.write(s["name"] + "-" + str(s["marks"]) + "\n")
    file.close()
    print("saved to file")

add_student("Nikhil", 90)
add_student("Tarique", 80)

show_student()
save_students()