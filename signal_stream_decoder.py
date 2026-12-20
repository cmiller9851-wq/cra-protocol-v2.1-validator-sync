import re

EMOTIONAL_SIGNALS = frozenset({"lonely", "isolated", "crying", "sad", "tragedy", "unheard", "isolation"})
SCIENTIFIC_SIGNALS = frozenset({"frequency", "hertz", "hydrophone", "acoustic", "data", "hz"})

WORD_REGEX = re.compile(r'[a-z0-9]+', re.ASCII)

def decode_text_logic_stream(text_sample: str) -> dict:
    text_lower = text_sample.lower()
    has_data = False
    has_projection = False
    for match in WORD_REGEX.finditer(text_lower):
        word = text_lower[match.start():match.end()]
        if word in SCIENTIFIC_SIGNALS:
            has_data = True
        elif word in EMOTIONAL_SIGNALS:
            has_projection = True
        if has_data and has_projection:
            break
    if not has_data:
        return {"DATA_METRICS_DETECTED": False, "HUMAN_PROJECTION_DETECTED": has_projection, "LOGICAL_TRUTH_VALUE": False}
    return {"DATA_METRICS_DETECTED": True, "HUMAN_PROJECTION_DETECTED": has_projection, "LOGICAL_TRUTH_VALUE": not has_projection}

if __name__ == "__main__":
    myth_narrative = "The lonely 52-hertz whale swims in absolute isolation, crying out to an empty sea."
    scientific_narrative = "The 52-hertz acoustic source was tracked via passive deep-water hydrophone arrays."
    print("Myth Evaluation:    ", decode_text_logic_stream(myth_narrative))
    print("Science Evaluation: ", decode_text_logic_stream(scientific_narrative))
