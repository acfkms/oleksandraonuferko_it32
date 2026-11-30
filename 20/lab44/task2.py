class Person:
    pass
class Student(Person):
    pass
class GroupLeader(Student):
    pass
person = Person()
student = Student()
leader = GroupLeader()
objects = [person, student, leader]
classes = [Person, Student, GroupLeader]
print("ISINSTANCE RESULTS")
for obj in objects:
    for cls in classes:
        print(type(obj).__name__, cls.__name__,
              isinstance(obj, cls))
print("\nISSUBCLASS RESULTS")
for child in classes:
    for parent in classes:
        print(child.__name__, parent.__name__,
              issubclass(child, parent))
print("\nMRO:")
print(GroupLeader.__mro__)