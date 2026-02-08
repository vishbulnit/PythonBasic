class Test:
    @classmethod
    def m1(cls):
        print(id(cls))
    @classmethod    
    def m2(cls):
        print(id(cls))

print(id(Test))
Test.m1()
Test.m2()        


class var_test:
    a=10
    def __init__(self):
        self.a=40
        print(self.a)

v1=var_test()
v1.a
print(var_test.a)



    


