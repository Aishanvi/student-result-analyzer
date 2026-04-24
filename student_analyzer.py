import matplotlib.pyplot as plt

def input_data():
    students = {}
    n = int(input("Enter number of students: "))
    if n <= 0:
        print("No students to analyze.")
        return {}

    for i in range(n):
        name = input("Enter student name: ")
        while True:
            marks_input = input("Enter marks: ")

            if marks_input.strip() == "":
                print("Marks cannot be empty. Try again.")
                continue

            try:
                marks = float(marks_input)
                break
            except ValueError:
                print("Invalid number. Enter numeric value.")
        students[name] = marks

    return students

# Analysis
def analyze_data(students):
    if not students:
        print("No data available.")
        return
    
    total = sum(students.values())
    average = total / len(students)

    highest = max(students, key=students.get)
    lowest = min(students, key=students.get)

    print("\n--- Result Analysis ---")
    print("Average Marks:", round(average, 2))
    print("Highest:", highest, students[highest])
    print("Lowest:", lowest, students[lowest])

def plot_graphs(students):
    if not students:
        return
    names = list(students.keys())
    marks = list(students.values())

    # Bar graph
    plt.figure()
    plt.bar(names, marks)
    plt.title("Student Marks Analysis")
    plt.xlabel("Students")
    plt.ylabel("Marks")
    plt.xticks(rotation=30)
    # Pie chart
    plt.figure()
    plt.pie(marks, labels=names, autopct='%1.1f%%')
    plt.title("Marks Distribution")
    plt.pie(marks, labels=names, autopct='%1.1f%%', startangle=90)

    plt.show()
students = input_data()
analyze_data(students)
plot_graphs(students)