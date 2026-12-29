"""Day 3 practice exercises: values, types, conversions, and printed output."""


def introduction(name, language):
    name = name.strip()
    language = language.strip()
    if not name or not language:
        raise ValueError("name and language must not be empty")
    return f"{name} is learning {language}."


def order_total(unit_price, quantity):
    if unit_price < 0:
        raise ValueError("unit price must be zero or greater")
    if quantity < 0:
        raise ValueError("quantity must be zero or greater")
    return unit_price * quantity


def split_minutes(total_minutes):
    if total_minutes < 0:
        raise ValueError("minutes must be zero or greater")
    hours = total_minutes // 60
    minutes = total_minutes % 60
    return hours, minutes


def main():
    name = input("Name: ")
    language = input("Programming language: ")
    try:
        price = float(input("Unit price: "))
        quantity = int(input("Quantity: "))
        print(introduction(name, language))
        print(f"Order total: {order_total(price, quantity):.2f}")
        print(f"Duration: {split_minutes(135)[0]} h {split_minutes(135)[1]} min")
    except ValueError as error:
        print(f"Input error: {error}")
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
