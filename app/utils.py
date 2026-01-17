import random

ALPHANUM = "0123456789abcdefghijklmnopqrstuvwxyz"


def generate_short_code() -> str:
    return "".join(random.choice(ALPHANUM) for _ in range(6))
