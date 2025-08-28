class employe:
    salary = 120000 # this is a class attribute
    language = "Python"

    def getinfo(self):
        print(f"the language is {self.language} and salary is {self.salary}")
    
    def done(self):
        print("your salaryis cradite")

a = employe()
a.getinfo()
a.done()

 