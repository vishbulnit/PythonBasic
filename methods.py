class Test:
    def __init__(self):
        self.a=10
    
    def m1(self):
        print(self.a)

    @classmethod
    def m2(cls):
        print("this is class method")
  
    @staticmethod
    def m3():
        print("this is static method")    

t=Test()
t.m1()
t.m2()
t.m3()
#Test.m1()
Test.m2()
Test.m3()


class TestTest:
    def m1(a):
        print("some method")
t=TestTest()
t.m1(10)
