#!/usr/bin/env python3\
# Created By:Kamche
# Created on: November 29, 2026
# This program ask the user for an angle
# to calculate using tangent and if the choice 2 is
# there then calculates the two or one angle.
import math


def main():
    print("Welcome to the Tangent Table Program")

    # Display tangent table
    print("\nTangent Table (0 to 360 degrees)")

    for angle in range(0, 361):
        if angle == 90 or angle == 270:
            print("This {} degree is undefined and equal to one.".format(angle))
        else:
            tangent = math.tan(math.radians(angle))
            print(
                "This {} degree is undefined and equal to {}.".format(
                    angle, round(tangent, 4)
                )
            )
    valid = 0

    # Validate menu choice
    print(
        "Today, you will be ask to enter one angle to calculate the tangent or you could add two angles to be added together and calculated. "
    )
    while valid == 0:
        try:
            entry = input("Enter 1 to calculate one angle or 2 to add two angles: ")
            choice = int(entry)
            if choice == 1 or choice == 2:
                valid = 1
            else:
                print("Please enter 1 or 2. ")
        except ValueError:
            print("{} is an invalid entry. enter a number.".format(entry))

    # validate angle of its input
    valid = 0

    while valid == 0:
        try:
            if choice == 1:
                angle = float(input("Enter an angle in degrees: "))
            else:
                angle1 = float(input("Enter the first angle: "))
                angle2 = float(input("Enter the second angle: "))
                angle = angle1 + angle2
                print("The combined angle is: {} degrees".format(angle))

            valid = 1
        except ValueError:
            print("{} is an invalid entry. enter a number.".format(choice))
            print(" Enter a numerical angle.")

    # Calculate tangent
    if angle % 180 == 90:
        print("The tangent is undefined.")
    else:
        tangent = math.tan(math.radians(angle))
        print("The tangent is: {}".format(round(tangent, 4)))


if __name__ == "__main__":
    main()
