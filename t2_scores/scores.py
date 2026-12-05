import requests
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

API_URL = "http://127.0.0.1:5000/api/scores"
CHART_FILE = "scores_chart.png"


def fetch_scores():
    response = requests.get(API_URL, timeout=10)
    response.raise_for_status()

    students = []
    for index, item in enumerate(response.json(), start=1):
        name = item.get("name")
        score = item.get("score")
        if not isinstance(name, str) or not name.strip() or score is None:
            print(f"Skipping record {index}: missing name or score")
            continue
        try:
            score_value = float(score)
        except (TypeError, ValueError):
            print(f"Skipping record {index} ({name}): invalid score {score!r}")
            continue
        students.append((name.strip(), score_value))
    return students


def average(students):
    if not students:
        return 0
    return sum(score for _, score in students) / len(students)


def draw_chart(students, avg):
    names = [name for name, _ in students]
    scores = [score for _, score in students]
    colours = ["#4c72b0" if s >= avg else "#c44e52" for s in scores]

    plt.figure(figsize=(9, 5))
    bars = plt.bar(names, scores, color=colours)
    plt.axhline(avg, color="black", linestyle="--", linewidth=1)
    plt.text(len(names) - 0.4, avg + 1.5, f"average {avg:.1f}", fontsize=9)

    for bar, score in zip(bars, scores):
        plt.text(bar.get_x() + bar.get_width() / 2, score + 1,
                 str(int(score)), ha="center", fontsize=9)

    plt.title("Student test scores")
    plt.xlabel("Student")
    plt.ylabel("Score out of 100")
    plt.ylim(0, 105)
    plt.tight_layout()
    plt.savefig(CHART_FILE, dpi=120)
    print(f"Chart saved as {CHART_FILE}")


def main():
    try:
        students = fetch_scores()
    except requests.RequestException as error:
        print("Could not reach the scores API. Is scores_api.py running?", error)
        return

    if not students:
        print("No valid records returned.")
        return

    avg = average(students)
    print(f"Students: {len(students)}")
    print(f"Average score: {avg:.2f}")
    print(f"Highest: {max(students, key=lambda s: s[1])}")
    print(f"Lowest: {min(students, key=lambda s: s[1])}")
    draw_chart(students, avg)


if __name__ == "__main__":
    main()