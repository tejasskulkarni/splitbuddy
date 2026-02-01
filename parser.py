def parse_bill_text(text, my_name, all_people):
    tokens = text.lower().replace(",", "").split()

    items = []
    consumers = {}

    # Find first number in tokens, default to 0
    price = 0
    for t in tokens:
        try:
            price = int(t)
            break
        except ValueError:
            continue

    for person in all_people:
        if person.lower() in text.lower():
            consumers.setdefault(person, []).append(price)

    return items, consumers


