def years_to_hundred():
    name = input("What is your name? ").strip()
    age = int(input("How old are you? "))

    if age >= 100:
        print(f"Hi {name}! You've already reached 100—cheers to that!")
    elif age < 0:
        print("Please enter a valid positive age.")
    else:
        years_left = 100 - age
        print(f"Hi {name}, you'll turn 100 in {years_left} years.")

if __name__ == "__main__":
    years_to_hundred()