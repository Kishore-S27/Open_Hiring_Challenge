"""Five small conditional and loop exercises for Domain 1."""


def classify_number(number):
    if number > 0:
        return "positive"
    if number < 0:
        return "negative"
    return "zero"


def grade_from_score(score):
    if not 0 <= score <= 100:
        raise ValueError("score must be from 0 to 100")
    if score >= 90:
        return "A"
    if score >= 80:
        return "B"
    if score >= 70:
        return "C"
    if score >= 60:
        return "D"
    return "F"


def sum_to_n(number):
    if number < 0:
        raise ValueError("number must be zero or greater")
    total = 0
    for value in range(1, number + 1):
        total += value
    return total


def count_vowels(text):
    vowels = "aeiou"
    count = 0
    for character in text.lower():
        if character in vowels:
            count += 1
    return count


def fizzbuzz(number):
    if number < 1:
        raise ValueError("number must be at least 1")
    results = []
    for value in range(1, number + 1):
        if value % 15 == 0:
            results.append("FizzBuzz")
        elif value % 3 == 0:
            results.append("Fizz")
        elif value % 5 == 0:
            results.append("Buzz")
        else:
            results.append(str(value))
    return results


if __name__ == "__main__":
    print("1.", classify_number(-3))
    print("2.", grade_from_score(80))
    print("3.", sum_to_n(5))
    print("4.", count_vowels("Data"))
    print("5.", fizzbuzz(5))
