'''
## private variables are not accessible outside the class
class MyClass:
    def __init__(self):
        self.__private_variable = 42  # Private variable

    def get_private_variable(self):
        return self.__private_variable  # Public method to access the private variable

object = MyClass()
# Accessing the private variable using the public method
print(object.__private_variable)
print(object.get_private_variable())  # Output: 42  
'''

## protected variables are accessible outside the class but should be treated as non-public
class MyClass:
    def __init__(self):
        self._protected_variable = 42  # Protected variable

    def get_protected_variable(self):
        return self._protected_variable  # Public method to access the protected variable

object = MyClass()
# Accessing the protected variable using the public method
print(dir(object))
print(object._protected_variable)
print(object.get_protected_variable())  # Output: 42
