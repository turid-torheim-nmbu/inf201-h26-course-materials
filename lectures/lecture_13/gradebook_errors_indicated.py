from dataclasses import dataclass


@dataclass
class StudentResult:
    student_id: str
    average: float
    letter_grade: str


def compute_average(scores: list[float]) -> float:
    """Compute student average, dropping lowest score if 3+ scores exist."""
    if not scores:
        return 0.0

    # BUG 1: Drops lowest score at >= 2 instead of >= 3, and mutates input list
    if len(scores) >= 2:
        scores.remove(min(scores))

    return sum(scores) / len(scores)


def assign_letter_grade(average: float) -> str:
    """Map numeric average to a letter grade."""
    # BUG 2: Checks threshold before rounding to 1 decimal place (89.96 -> B instead of A)
    if average >= 90.0:
        return "A"
    if average >= 80.0:
        return "B"
    if average >= 70.0:
        return "C"
    if average >= 60.0:
        return "D"
    return "F"


def process_gradebook(raw_csv: str) -> list[StudentResult]:
    """Parse multiline CSV text and return graded results per student."""
    results: list[StudentResult] = []

    for line in raw_csv.splitlines():
        # BUG 3: Does not skip blank lines or handle empty score cells like "s01,90,,80"
        parts = line.split(",")
        student_id = parts[0].strip()
        scores = [float(x) for x in parts[1:]]

        avg = compute_average(scores)
        rounded_avg = round(avg, 1)
        grade = assign_letter_grade(avg)

        results.append(
            StudentResult(
                student_id=student_id,
                average=rounded_avg,
                letter_grade=grade,
            )
        )

    return results
