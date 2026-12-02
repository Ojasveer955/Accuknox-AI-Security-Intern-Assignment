import sys
import requests
import matplotlib.pyplot as plt

API_URL = "https://www.api.com/scores"
req_timeout_seconds = 10


def fetch_scores():  # Fetch student test scores from the API.
    try:
        response = requests.get(API_URL, timeout=req_timeout_seconds)
        response.raise_for_status()
        payload = response.json()
    except requests.exceptions.RequestException as exc:
        raise RuntimeError(f"Failed to fetch data from API: {exc}") from exc
    except ValueError as exc:
        raise RuntimeError(f"API returned invalid JSON: {exc}") from exc

    if not isinstance(payload, list):
        raise RuntimeError("Expected a JSON list of student records.")

    students = []
    for item in payload:
        if not isinstance(item, dict):
            continue
        name = item.get("name")
        score = item.get("score")
        if not name or not isinstance(score, (int, float)) or isinstance(score, bool):
            continue
        students.append({
            "name": str(name).strip(),
            "score": float(score),
        })
    return students


def calculate_average(students):  # Calculate the average test score.
    if not students:
        return 0.0
    total = sum(student["score"] for student in students)
    return total / len(students)


def plot_scores(students, avg_score):  # Create and display a bar chart of student scores.
    names = [student["name"] for student in students]
    scores = [student["score"] for student in students]

    plt.figure(figsize=(10, 6))
    bars = plt.bar(names, scores, color="steelblue", edgecolor="black")

    # Add a horizontal line for the average score
    plt.axhline(avg_score, color="red", linestyle="--", linewidth=1.5, label=f"Average: {avg_score:.2f}")

    # Display exact score values on top of each bar
    for bar in bars:
        height = bar.get_height()
        plt.text(
            bar.get_x() + bar.get_width() / 2,
            height + 1,
            f"{height:.1f}",
            ha="center",
            va="bottom",
            fontsize=9,
        )

    plt.title("Student Test Scores")
    plt.xlabel("Students")
    plt.ylabel("Score")
    plt.ylim(0, max(scores) + 10)
    plt.xticks(rotation=45, ha="right")
    plt.legend()
    plt.tight_layout()
    plt.show()


def main():
    try:
        students = fetch_scores()
        if not students:
            print("No valid student score records found.")
            return
        avg_score = calculate_average(students)
        print(f"Fetched {len(students)} student records.")
        print(f"Average Score: {avg_score:.2f}")
        plot_scores(students, avg_score)
    except RuntimeError as exc:
        print(f"Error: {exc}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
