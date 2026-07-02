def filter_by_state(list_1, state="EXECUTED"):
    """функция
    filter_by_state,
    которая принимает список словарей и опционально значение для ключа
    state
    (по умолчанию
    'EXECUTED').
    Функция возвращает новый список словарей, содержащий только те словари, у которых ключ
    state
    соответствует указанному значению.
    """
    list_2 = []
    list_index = 0
    while list_index < len(list_1):
        if list_1[list_index]["state"] == state:
            list_2.append(list_1[list_index])
        list_index += 1
    return list_2


def sort_by_date(list_2, desc=True):
    """sort_by_date,
    которая принимает список словарей и необязательный параметр, задающий порядок сортировки (по умолчанию — убывание).
    Функция должна возвращать новый список, отсортированный по дате (date).
    """
    if desc:
        list_new = sorted(list_2, key=lambda item: item["date"], reverse=desc)
    else:
        list_new = sorted(list_2, key=lambda item: item["date"], reverse=desc)
    return list_new
