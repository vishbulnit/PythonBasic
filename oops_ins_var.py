
class Test:
    c=10
    def __init__(self):
        self.a=10
        self.b=20
    def m1(self):
        self.c=30
        d=40
t=Test()
t.m1()
print(t.__dict__)
print(t.c)

