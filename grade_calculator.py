name = input("Enter your name: ")

m1 = int(input("Enter marks in subject 1: "))
m2 = int(input("Enter marks in subject 2: "))
m3 = int(input("Enter marks in subject 3: "))

if (m1 < 0 or m1 > 100 or
    m2 < 0 or m2 > 100 or
    m3 < 0 or m3 > 100):

    print("Invalid marks! Enter marks between 0 and 100.")

else:
    average = (m1 + m2 + m3) / 3

    print("Student:", name)
    print("Average:", round(average, 2))

    if average >= 90:
        print("Grade: A+")
    elif average >= 80:
        print("Grade: A")
    elif average >= 70:
        print("Grade: B")
    elif average >= 60:
        print("Grade: C")
    elif average >= 40:
        print("Grade: D")
    else:
        print("Grade: Fail")