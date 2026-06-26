import random

def get_numbers_ticket(min: int, max: int, quantity: int):
    result = []

    if type(min) != int or type(max) != int or type(quantity) != int:
        return result

    if min < 0 or max > 1000 or max < min or quantity < min or quantity > max:
        return result

    while len(result) < quantity:
        candidate = random.randint(min, max)
        if candidate not in result:
            result.append(candidate)

    return sorted(result)

if __name__ == '__main__':
    print(get_numbers_ticket(min=1, max=49, quantity=5))
    print(get_numbers_ticket(min='dasd', max=49, quantity=5))
    print(get_numbers_ticket(min=50, max=49, quantity=5))
    print(get_numbers_ticket(min=1, max=49, quantity=50))
    print(get_numbers_ticket(min=1, max=49, quantity=-1))
