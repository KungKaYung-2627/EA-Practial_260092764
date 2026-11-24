def main():
    length = float(input("Enter the length: "))
    width = float(input("Enter the width: "))
    height = float(input("Enter the height: "))

    volume = length * width * height * 1/3
    print("The volume of a Pyramid is " + float(volume))



if __name__ == "__main__":
    # execute only if run as a script
    main()