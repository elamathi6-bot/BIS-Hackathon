def clean_text(text):
    lines = text.split("\n")
    cleaned = [line.strip() for line in lines if len(line.strip()) > 3]
    return "\n".join(cleaned)