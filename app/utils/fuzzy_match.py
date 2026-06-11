from rapidfuzz import process


def best_match(word, choices):
    match = process.extractOne(word, choices)

    if match and match[1] > 70:
        return match[0]

    return None