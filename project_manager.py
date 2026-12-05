class Project:
    def __init__(self, title, technology):
        self.title = title
        self.technology = technology

    def display(self):
        print(f"Project: {self.title}")
        print(f"Technology: {self.technology}")


project1 = Project("Portfolio Website", "HTML, CSS")
project2 = Project("Student Management System", "Python, OOP")

project1.display()
print()
project2.display()
