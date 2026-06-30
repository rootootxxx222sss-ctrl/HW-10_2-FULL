def mask_account_card(card_or_account_info: str) -> str:
    parts = card_or_account_info.split()

    if len(parts) < 2:
        return "Ошибка: недостаточно данных. Укажите тип и номер карты/счета"

    if len(parts) > 2:
        return "Ошибка: введено больше 2 подстрок. Пожалуйста, введите тип и номер через пробел"

    card_type = parts[0] if len(parts) == 2 else ' '.join(parts[:-1])
    number = parts[-1]

    if not number.isdigit():
        return f"Ошибка: '{number}' не является корректным номером"

    try:
        if parts[0] == 'Счет':
            masked_number = get_mask_account(number)
            return f"{card_type} {masked_number}"
        else:
            if len(number) == 16:
                masked_number = get_mask_card_number(number)
                return f"{card_type} {masked_number}"
            else:
                return f"Ошибка: номер карты должен содержать 16 цифр"
    except ValueError as e:
        return f"Ошибка: {str(e)}"


def get_date(date_string: str) -> str:
    try:
        date_part = date_string.split('T')
        date_obj = datetime.strptime(date_part, '%Y-%m-%d')
        return date_obj.strftime('%d.%m.%Y')
    except (ValueError, AttributeError):
        return "Ошибка: некорректный формат даты"