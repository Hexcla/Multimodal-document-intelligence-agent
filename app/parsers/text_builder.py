def build_ocr_text(
    ocr_result
):

    lines = []

    for item in ocr_result:

        lines.append(
            item["text"]
        )

    return "\n".join(lines)