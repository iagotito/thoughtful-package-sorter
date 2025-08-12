def sort(width, height, length, mass):
    volume = width * height * length
    is_bulky = volume >= 1000000 or width >= 150 or height >= 150 or length >= 150
    is_heavy = mass >= 20

    if is_bulky and is_heavy:
        return "REJECTED"
    if is_bulky or is_heavy:
        return "SPECIAL"
    return "STANDARD"


if __name__ == "__main__":
    try:
        width = float(input("Enter package width (cm): "))
        height = float(input("Enter package height (cm): "))
        length = float(input("Enter package length (cm): "))
        mass = float(input("Enter package mass (kg): "))

        result = sort(width, height, length, mass)
        print(f"Package should go to: {result}")
    except ValueError:
        print("Please enter valid numerical values")
