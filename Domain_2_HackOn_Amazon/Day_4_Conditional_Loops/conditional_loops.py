"""Five beginner conditional and loop exercises for Challenge 39."""


def ticket_price(age):
    if age < 0:
        raise ValueError("age must be zero or greater")
    if age < 5:
        return 0
    if age < 18:
        return 5
    return 10


def classify_triangle(first, second, third):
    sides = (first, second, third)
    if any(side <= 0 for side in sides):
        return "invalid"
    if first + second <= third or first + third <= second or second + third <= first:
        return "invalid"
    if first == second == third:
        return "equilateral"
    if first == second or first == third or second == third:
        return "isosceles"
    return "scalene"


def count_even(numbers):
    count = 0
    for number in numbers:
        if number % 2 == 0:
            count += 1
    return count


def multiplication_table(number):
    table = []
    for multiplier in range(1, 11):
        table.append(number * multiplier)
    return table


def factorial(number):
    if number < 0:
        raise ValueError("number must be zero or greater")
    result = 1
    for value in range(2, number + 1):
        result *= value
    return result


if __name__ == "__main__":
    print("1.", ticket_price(18))
    print("2.", classify_triangle(3, 3, 4))
    print("3.", count_even([2, 3, 4]))
    print("4.", multiplication_table(3))
    print("5.", factorial(5))
