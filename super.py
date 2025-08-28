class one:
    def __init__(self):
        print("one")
    a = 1

class two(one):
    def __init__(self):
        super().__init__()
        print("two")
    b = 2

class three(two):
    def __init__(self):
        super().__init__()
        print("three")

    

e = three()
print(e.a,e.b,e.c)

    