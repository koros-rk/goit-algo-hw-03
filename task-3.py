import re

raw_numbers = [
    "067\\t123 4567",
    "(095) 234-5678\\n",
    "+380 44 123 4567",
    "380501234567",
    "    +38(050)123-32-34",
    "     0503451234",
    "(050)8889900",
    "38050-111-22-22",
    "38050 111 22 11   ",
]

def normalize_phone(phone_number: str) -> str:
    phone_number = phone_number.strip()
    phone_number = re.sub(r'[()\n\t\\n\\t -]', '', phone_number)

    if  phone_number.startswith('380'):
        phone_number = "+" + phone_number

    if phone_number.startswith('0'):
        phone_number = "+38" + phone_number

    return phone_number

if __name__ == '__main__':
    print([normalize_phone(phone) for phone in raw_numbers])
