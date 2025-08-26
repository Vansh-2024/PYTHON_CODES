angle1 = int(input("Enter first angle: "))
angle2 = int(input("Enter second angle: "))
angle3 = int(input("Enter third angle: "))

if angle1 + angle2 + angle3 == 180 and angle1 > 0 and angle2 > 0 and angle3 > 0:
    if angle1 == 90 or angle2 == 90 or angle3 == 90:
        print("The triangle is a Right triangle.")
    elif angle1 > 90 or angle2 > 90 or angle3 > 90:
        print("The triangle is an Obtuse triangle.")
    else:
        print("The triangle is an Acute triangle.")
else:
    print("The angles do not form a valid triangle.")
