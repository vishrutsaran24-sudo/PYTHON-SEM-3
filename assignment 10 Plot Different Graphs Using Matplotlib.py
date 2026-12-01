# Assignment 10

import matplotlib.pyplot as plt

# Line Plot

x = [1, 2, 3, 4, 5]
y = [10, 20, 30, 40, 50]

plt.plot(x, y)

plt.title("Line Plot")
plt.xlabel("X Values")
plt.ylabel("Y Values")

plt.show()


# Scatter Plot

x = [1, 2, 3, 4, 5]
y = [5, 10, 15, 20, 25]

plt.scatter(x, y)

plt.title("Scatter Plot")
plt.xlabel("X Values")
plt.ylabel("Y Values")

plt.show()


# Box Plot

data = [10, 20, 30, 40, 50, 60, 70]

plt.boxplot(data)

plt.title("Box Plot")

plt.show()


# Bar Chart

names = ["A", "B", "C", "D"]
marks = [80, 70, 90, 60]

plt.bar(names, marks)

plt.title("Bar Chart")
plt.xlabel("Students")
plt.ylabel("Marks")

plt.show()


# Pie Chart

subjects = ["Python", "C++", "DBMS", "Maths"]
marks = [30, 25, 20, 25]

plt.pie(marks, labels=subjects, autopct="%1.1f%%")

plt.title("Pie Chart")

plt.show()
