class employe():
    company = "microsoft"

    def show(self):
        print(f"company name is {self.company}")

class main(employe):
    company = "google"
    def language(self):
        language = "py"
        print(f"language name is {self.language}")

a = employe() 
b = main()

print(a.company,b.company)