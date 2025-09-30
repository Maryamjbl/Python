grocery = ["Bread", "Milk", "Rice"]
print(grocery[1])

courses = ["Java", "Python", "MERN"]

courses[1] = "C++"

courses.append("MongoDB")
courses.append("ChatGPT & AI Tools")
print(courses)

last_course = courses.pop()
print(last_course)

x = len(courses)
print(x)

print(" List of Courses ")
for i in range(x):
    j = i + 1
    print("Course " + str(j) + " -> " + courses[i])