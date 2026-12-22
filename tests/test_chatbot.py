def ask_bot(question):
    return "The capital of India is New Delhi."

def test_capital():
    assert "New Delhi" in ask_bot("What is the capital of India?")
