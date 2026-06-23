def group_words_by_line(ocr_result):

    print("Entered Parser")

    lines = {}

    tolerance = 15

    for item in ocr_result:

        text = item["text"]
        y = int(item["bbox"][0][1])

        matched_line = None

        for existing_y in lines.keys():

            if abs(y - existing_y) <= tolerance:
                matched_line = existing_y
                break

        if matched_line is None:
            lines[y] = [text]
        else:
            lines[matched_line].append(text)

    print("Parser Finished")

    return lines

def build_name_rows(names):

    rows = {}

    tolerance = 20

    for item in names:

        text = item["text"]
        y = int(item["bbox"][0][1])

        matched_row = None

        for existing_y in rows.keys():

            if abs(y - existing_y) <= tolerance:
                matched_row = existing_y
                break

        if matched_row is None:
            rows[y] = [text]
        else:
            rows[matched_row].append(text)

    return rows
import re

def clean_price(price):

    if price is None:
        return "0"
    price = str(price)
    price = price.upper()

    price = price.replace("O", "0")
    price = price.replace("Q", "0")
    price = price.replace("J", "0")

    price = re.sub(
        r"[^0-9,]",
        "",
        price
    )

    return price

def build_receipt_items(rows, prices):

    items = []

    row_list = []

    ignore_keywords = [
        "date",
        "table",
        "pax",
        "cashier",
        "thank",
        "please",
        "dirty duck",
        "ubud",
        "hanoman"
    ]

    for y, words in rows.items():

        row_name = " ".join(words)

        row_name_lower = row_name.lower()

        if any(
            keyword in row_name_lower
            for keyword in ignore_keywords
        ):
            continue

        row_list.append(
            {
                "y": y,
                "name": row_name
            }
        )

    for row in row_list:

        best_price = None
        smallest_diff = 9999

        for price in prices:

            price_y = int(price["bbox"][0][1])

            diff = abs(row["y"] - price_y)

            if diff < smallest_diff:

                smallest_diff = diff
                best_price = price["text"]

        items.append(
            {
                "name": row["name"],
                "price": clean_price(best_price)
            }
        )

    return items