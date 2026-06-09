# ---- school class organiser ----

classmates = ["Aarav", "Priya", "Rahul", "Dev", "Ilisha"]
print("Class list:", classmates)

print("Toatal students: ", len(classmates))
print("Fist student: ", classmates[0])
print("Last student: ", classmates[-1])
print("First three students: ", classmates[:3])

classmates.append("Elina")
print("After adding Elina: ", classmates)

classmates.remove("Dev")
print("After removing Dev: ", classmates)

classmates.sort()
print("Sorted alphabetically: ", classmates)

classmates.reverse()
print("Reversed: ", classmates)