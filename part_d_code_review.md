# Part D --- Code Review & Improvement

## 1. Exact Prompt

    Write a Python function that takes two dictionaries representing student grades
    from two different semesters and produces a merged report showing:

    - combined GPA
    - grade trend (improving/declining/stable)
    - subjects common to both semesters

    Use defaultdict and dict comprehension.

------------------------------------------------------------------------

# 2. AI Generated Code

``` python
from collections import defaultdict
from typing import Dict, Any

def merge_student_grades(sem1: Dict[str, float], sem2: Dict[str, float]) -> Dict[str, Any]:

    combined = defaultdict(list)

    for subject, grade in sem1.items():
        combined[subject].append(grade)

    for subject, grade in sem2.items():
        combined[subject].append(grade)

    sem1_gpa = sum(sem1.values()) / len(sem1) if sem1 else 0
    sem2_gpa = sum(sem2.values()) / len(sem2) if sem2 else 0

    combined_grades = [g for grades in combined.values() for g in grades]
    combined_gpa = round(sum(combined_grades) / len(combined_grades), 2)

    if sem2_gpa > sem1_gpa:
        trend = "improving"
    elif sem2_gpa < sem1_gpa:
        trend = "declining"
    else:
        trend = "stable"

    common_subjects = list(set(sem1.keys()) & set(sem2.keys()))

    subject_averages = {
        subject: round(sum(grades) / len(grades), 2)
        for subject, grades in combined.items()
    }

    return {
        "combined_gpa": combined_gpa,
        "trend": trend,
        "common_subjects": common_subjects,
        "subject_averages": subject_averages
    }
```

------------------------------------------------------------------------

# 3. Critical Evaluation

## 3.1 Missing Subjects Handling

The code **handles missing subjects reasonably well** because it uses
`defaultdict(list)` when combining grades.

Example:

    sem1 = {"math": 80}
    sem2 = {"python": 90}

Both subjects are still included in the final averages.

However, there is **no validation for invalid grades or missing
values**.

------------------------------------------------------------------------

## 3.2 Safe Use of `.get()`

The code does **not use `.get()`** when accessing dictionary values.

Instead it uses:

    for subject, grade in sem1.items()

This is safe in this case, but `.get()` would be useful when accessing
optional keys in nested structures.

------------------------------------------------------------------------

## 3.3 Trend Calculation

Trend logic:

    if sem2_gpa > sem1_gpa → improving
    elif sem2_gpa < sem1_gpa → declining
    else → stable

This is **correct in principle**, but it does not consider:

-   missing semester data
-   very small differences due to rounding

A tolerance threshold could improve accuracy.

------------------------------------------------------------------------

## 3.4 Edge Case Handling

Handled cases:

✔ Empty semester dictionaries\
✔ Different subjects between semesters

Missing cases:

-   Both semesters empty
-   Non-numeric grade values
-   Division by zero safety checks

------------------------------------------------------------------------

## 3.5 Pythonic Style

Good points:

-   Uses `defaultdict`
-   Uses dict comprehension
-   Uses list comprehension

Possible improvements:

-   More modular structure
-   clearer variable naming
-   helper functions for GPA calculation

------------------------------------------------------------------------

# 4. Improved Implementation

``` python
from collections import defaultdict
from typing import Dict, List, Any


def calculate_gpa(grades: Dict[str, float]) -> float:
    """Calculate GPA from a dictionary of grades."""

    if not grades:
        return 0.0

    values = [g for g in grades.values() if isinstance(g, (int, float))]

    if not values:
        return 0.0

    return round(sum(values) / len(values), 2)


def merge_student_grades(
    sem1: Dict[str, float],
    sem2: Dict[str, float]
) -> Dict[str, Any]:
    """
    Merge two semester grade dictionaries and produce an analytics report.

    Args:
        sem1: Semester 1 grades {subject: grade}
        sem2: Semester 2 grades {subject: grade}

    Returns:
        dict containing:
        - combined_gpa
        - trend
        - common_subjects
        - subject_averages
    """

    combined: defaultdict[str, List[float]] = defaultdict(list)

    for subject, grade in sem1.items():
        combined[subject].append(grade)

    for subject, grade in sem2.items():
        combined[subject].append(grade)

    sem1_gpa = calculate_gpa(sem1)
    sem2_gpa = calculate_gpa(sem2)

    all_grades = [grade for grades in combined.values() for grade in grades]

    combined_gpa = round(sum(all_grades) / len(all_grades), 2) if all_grades else 0.0

    if sem2_gpa > sem1_gpa:
        trend = "improving"
    elif sem2_gpa < sem1_gpa:
        trend = "declining"
    else:
        trend = "stable"

    common_subjects = sorted(set(sem1) & set(sem2))

    subject_averages = {
        subject: round(sum(grades) / len(grades), 2)
        for subject, grades in combined.items()
    }

    return {
        "combined_gpa": combined_gpa,
        "trend": trend,
        "common_subjects": common_subjects,
        "subject_averages": subject_averages,
    }
```

------------------------------------------------------------------------

# 5. Improvements Achieved

✔ Clear helper function for GPA\
✔ Better edge-case handling\
✔ Cleaner type hints\
✔ Safer numeric validation\
✔ More maintainable architecture

------------------------------------------------------------------------

# 6. Key Engineering Takeaway

Good data-processing functions should prioritize:

-   **Robust input validation**
-   **Separation of concerns**
-   **Readable and Pythonic code**
-   **Clear documentation**
