def calculate_confidence(
    baseline_count,
    llm_count,
    subtotal,
    tax,
    grand_total
):

    confidence = 0

    if baseline_count > 0:

        ratio = (
            min(
                baseline_count,
                llm_count
            )
            /
            max(
                baseline_count,
                llm_count
            )
        )

        confidence += int(
            ratio * 50
        )

    if subtotal > 0:
        confidence += 20

    if tax > 0:
        confidence += 10

    if grand_total > 0:
        confidence += 20

    return min(
        confidence,
        100
    )