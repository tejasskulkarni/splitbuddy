def calculate_final_split(items, item_consumers, total_bill):
    person_subtotal = {}

    for item, price in items.items():
        consumers = item_consumers[item]
        share = price / len(consumers)

        for person in consumers:
            person_subtotal[person] = person_subtotal.get(person, 0) + share

    pre_gst_total = sum(person_subtotal.values())
    gst_factor = total_bill / pre_gst_total

    final_amounts = {
        person: round(amount * gst_factor, 2)
        for person, amount in person_subtotal.items()
    }

    return final_amounts
