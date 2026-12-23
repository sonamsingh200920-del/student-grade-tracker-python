def calculate_grade(average):
    if average >= 85:
        return "Excellent (5)"
    elif average >= 70:
        return "Good (4)"
    elif average >= 50:
        return "Satisfactory (3)"
    return "Needs Improvement (2)"

def main():
    subjects = {
        "Mathematics": 88,
        "Physics": 82,
        "Computer Science": 94,
        "English": 86,
    }

    total = sum(subjects.values())
    average = total / len(subjects)
    grade = calculate_grade(average)

    print("Academic Summary")
    print("-" * 24)
    for subject, score in subjects.items():
        print(f"{subject}: {score}/100")
    print("-" * 24)
    print(f"Average Score: {average:.2f}")
    print(f"Standing: {grade}")

if __name__ == "__main__":
    main()
