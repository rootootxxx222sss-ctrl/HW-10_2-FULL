def get_mask_card_number(card_number: str) -> str:
    digits = "".join(filter(str.isdigit, str(card_number)))

    if len(digits) < 10:
        raise ValueError("Номер карты должен содержать не менее 10 цифр")

    first_6 = digits[:6]
    last_4 = digits[-4:]
    masked = first_6 + "*" * 6 + last_4
    blocks = [masked[i : i + 4] for i in range(0, len(masked), 4)]
    return " ".join(blocks)


def get_mask_account(account_number: str) -> str:
    digits = "".join(filter(str.isdigit, str(account_number)))

    if len(digits) < 4:
        raise ValueError("Номер счёта должен содержать не менее 4 цифр")

    last_4 = digits[-4:]
    return "**" + last_4
