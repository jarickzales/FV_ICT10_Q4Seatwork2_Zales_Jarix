from pyscript import document, display


class Classmate:
    def __init__(self, name, section, subject):
        self.name = name
        self.section = section
        self.subject = subject

    def introduce(self):
        return f"Good day, I am {self.name} from {self.section}. My favorite subject is {self.subject}."

#base "people" in my class
#I got help from Alexander C. Tacan. I thank him so much as to how to get them into a list
classmates = []
classmates.append(Classmate('Jarix', 'Topaz', 'Math'))
classmates.append(Classmate('Fil', 'Topaz', 'English'))
classmates.append(Classmate('Gio', 'Topaz', 'Math'))
classmates.append(Classmate('Martina', 'Topaz', 'SS'))
classmates.append(Classmate('Alexi', 'Topaz', 'Music'))


def show_classmates(e=None): #function to show current classmates
    if classmates:
        lines = [c.introduce() for c in classmates]
        document.getElementById('msg').innerText = "\n\n".join(lines)
    else:
        document.getElementById('msg').innerText = "No classmates yet."


def add_classmates(e=None): #add a new classmate inside the list above
    name = document.getElementById('name').value.strip() #.strip removes any extra white spaces and characters from field
    section = document.getElementById('section').value.strip()
    subject = document.getElementById('subject').value.strip()

    if len(name) >= 1 and len(section) >= 1 and len(subject) >= 1: #checks if field is empty, if not, adds new data to set
        newclassmate = Classmate(name, section, subject)
        classmates.append(newclassmate)
        display('Someone new has joined your class!', target='msg')
        
        show_classmates()
        document.getElementById('name').value = ''
        document.getElementById('section').value = ''
        document.getElementById('subject').value = ''

    else:
        display('If you want someone new to join your class, please fill out all the required fields.', target='msg')

