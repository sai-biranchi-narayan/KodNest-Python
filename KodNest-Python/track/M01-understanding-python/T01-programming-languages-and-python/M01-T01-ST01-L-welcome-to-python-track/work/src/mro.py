
class A:
    def show(self):
        print("This is A")


class B(A):
    def show(self):
        print("This is B")


class C(A):
    def show(self):
        print("This is C")


class D(B, C):
    pass


# Creating an instance
d = D()
d.show()

print(D.__mro__)  # This will print the method resolution order of
print(D.mro())    # This will also print the method resolution order


class A:
    def show(self):
        print("This is A")


class B(A):
    pass


class C(A):
    pass


class D(B, C):
    pass


# Creating an instance
d = D()
d.show()  # Output: This is A
print(D.__mro__)  # D B C A Obj


print("----------------------------------------")

class A:
    pass


class B(A):
    pass


class C(A):
    pass


class D(B, C):
    pass


class E(C):
    pass


class F(D, E):
    pass


print(F.mro())
# F D B E C A Obj
