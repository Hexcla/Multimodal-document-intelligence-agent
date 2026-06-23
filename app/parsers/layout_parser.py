def split_columns(ocr_result):

    qtys = []
    names = []
    prices = []

    for item in ocr_result:

        text = item["text"]

        x = int(item["bbox"][0][0])

        if x < 280 and text.isdigit():

            qtys.append(item)

        elif x > 800:

            prices.append(item)

        else:

            names.append(item)

    return qtys, names, prices