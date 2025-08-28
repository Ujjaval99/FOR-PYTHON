class num:
    a = 1
    
    @classmethod
    def num1(n):
        print(f"the value of a is {n.a}")

b = num()   
b.a = 45

b.num1()