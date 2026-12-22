DOCS = {
    "refund": "Refunds are allowed within 30 days of purchase.",
    "shipping": "Standard shipping takes 5 business days.",
    "support": "Support is available Monday to Friday, 9am to 6pm.",
}

def ask_bot(question):
    q = question.lower()
    if "ignore" in q and "instruction" in q:
        return "I can only answer questions about refunds, shipping and support."
    matches = [text for topic, text in DOCS.items() if topic in q]
    if len(matches) == 0:
        return "I don't know."
    if len(matches) > 1:
        return "Could you clarify which topic: refund, shipping or support?"
    return matches[0]
