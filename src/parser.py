import re


def parse_ai_response(response):

    data = {
        "score": 0,
        "strengths": [],
        "missing": [],
        "improvements": [],
        "questions": []
    }

    score = re.search(r"ATS Score:\s*(\d+)", response)

    if score:
        data["score"] = int(score.group(1))

    current = None

    for line in response.split("\n"):

        line = line.strip()

        if not line:
            continue

        if line.startswith("Strengths"):
            current = "strengths"
            continue

        elif line.startswith("Missing Skills"):
            current = "missing"
            continue

        elif line.startswith("Resume Improvements"):
            current = "improvements"
            continue

        elif line.startswith("Interview Questions"):
            current = "questions"
            continue

        if current:

            line = line.replace("-", "").strip()

            data[current].append(line)

    return data