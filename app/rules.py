def detect_category(description):

    text = description.lower()

    if any(word in text for word in [
        "fire",
        "flames",
        "burning",
        "smoke"
    ]):
        return "Fire"

    if any(word in text for word in [
        "gas leak",
        "gas leakage",
        "gas smell",
        "gas cylinder"
    ]):
        return "Gas"

    if any(word in text for word in [
        "pothole",
        "road",
        "street",
        "highway",
        "footpath"
    ]):
        return "Road"

    if any(word in text for word in [
        "water",
        "leak",
        "pipe",
        "pipeline",
        "water supply"
    ]):
        return "Water"

    if any(word in text for word in [
        "electricity",
        "power",
        "streetlight",
        "electric wire",
        "transformer"
    ]):
        return "Electricity"

    if any(word in text for word in [
        "garbage",
        "waste",
        "trash",
        "dump"
    ]):
        return "Waste"

    return "General"


def detect_priority(description):

    text = description.lower()

    critical_keywords = [
        "fire",
        "explosion",
        "gas leak",
        "collapsed building",
        "exposed electrical wire",
        "electrical shock",
        "life threatening"
    ]

    high_keywords = [
        "accident",
        "dangerous",
        "major leak",
        "flood",
        "electrical hazard",
        "large pothole",
        "emergency"
    ]

    medium_keywords = [
        "pothole",
        "streetlight",
        "garbage",
        "leaking pipe",
        "broken road",
        "water leakage"
    ]

    for keyword in critical_keywords:

        if keyword in text:
            return "Critical"

    for keyword in high_keywords:

        if keyword in text:
            return "High"

    for keyword in medium_keywords:

        if keyword in text:
            return "Medium"

    return "Low"