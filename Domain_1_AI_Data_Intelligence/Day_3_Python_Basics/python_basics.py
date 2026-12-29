"""Day 3 practice: variables, data types, input, and output."""


def make_profile(name, age, average_mark):
    """Validate converted inputs and return a simple profile string."""
    name = name.strip()
    if not name:
        raise ValueError("name must not be empty")
    if age < 0:
        raise ValueError("age must be zero or greater")
    if not 0 <= average_mark <= 100:
        raise ValueError("average mark must be from 0 to 100")
    return f"{name} is {age} years old; average mark: {average_mark:.1f}%."


def main():
    name = input("Name: ")
    try:
        age = int(input("Age in years: "))
        average_mark = float(input("Average mark (0-100): "))
        print(make_profile(name, age, average_mark))
    except ValueError as error:
        print(f"Input error: {error}")
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
