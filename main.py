from pyscript import display, HTML, document

class Classmate:
    def __init__(self, name, section, favorite_subject):
        self.name = name
        self.section = section
        self.favorite_subject = favorite_subject

    def introduce(self):
        return "Hi! I am " + self.name + " from " + self.section + ". My favorite subject is " + self.favorite_subject + "."

records = [
    Classmate("Niall", "10-Emerald", "Math"),
    Classmate("Zayn", "10-Ruby", "Science"),
    Classmate("Liam", "10-Sapphire", "ICT"),
    Classmate("Harry", "10-Amethyst", "Social Studies"),
    Classmate("Louis", "10-Topaz", "PE")
]

def save_student(event):
    name = document.getElementById("name").value
    sec = document.getElementById("section").value
    subj = document.getElementById("favorite_subject").value

    if name and sec and subj:
        records.append(Classmate(name, sec, subj))

        document.getElementById("name").value = ""
        document.getElementById("section").value = ""
        document.getElementById("favorite_subject").value = ""

        if document.getElementById("listBox").style.display == "block":
            show_students()

def show_students():
    container = document.getElementById("studentList")
    container.innerHTML = ""

    for student in records:
        display(HTML(f"<div class='item'>{student.introduce()}</div>"),
                target="studentList",
                append=True)

def toggle_students(event):
    box = document.getElementById("listBox")

    if box.style.display == "block":
        box.style.display = "none"
    else:
        show_students()
        box.style.display = "block"