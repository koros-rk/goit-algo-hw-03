import random


def get_numbers_ticket(min: int, max: int, quantity: int):
    result = []

    if type(min) is not int or type(max) is not int or type(quantity) is not int:
        return result

    if min < 0 or max > 1000 or max < min or max - min < quantity:
        return result

    while len(result) < quantity:
        candidate = random.randint(min, max)
        if candidate not in result:
            result.append(candidate)

    return sorted(result)


if __name__ == "__main__":
    print(get_numbers_ticket(min=1, max=49, quantity=5))
    print(get_numbers_ticket(min="dasd", max=49, quantity=5))
    print(get_numbers_ticket(min=50, max=49, quantity=5))
    print(get_numbers_ticket(min=1, max=49, quantity=-1))
    print(get_numbers_ticket(min=10, max=20, quantity=5))
    print(get_numbers_ticket(min=10, max=14, quantity=6))
