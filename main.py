from rules import rules
from report import save_report

print("=" * 45)
print("AI Career Recommendation Expert System")
print("Version 2.0")
print("=" * 45)

name = input("Enter your name: ")

facts = []


def ask(question):

    while True:

        answer = input(
            question + " (yes/no): "
        ).lower()

        if answer in ["yes", "no"]:
            return answer == "yes"

        print(
            "Please enter only yes or no."
        )


questions = {
    "likes_math":
        "Do you enjoy Mathematics?",

    "likes_coding":
        "Do you enjoy Coding?",

    "likes_problem_solving":
        "Do you enjoy Problem Solving?",

    "likes_data":
        "Do you enjoy Data Analysis?",

    "likes_web":
        "Do you enjoy Websites?",

    "likes_design":
        "Do you enjoy Designing?",

    "likes_security":
        "Do you enjoy Security topics?",

    "likes_creativity":
        "Do you enjoy Creative work?",

    "likes_mobile":
        "Do you enjoy Mobile Apps?"
}


for fact, question in questions.items():

    if ask(question):
        facts.append(fact)


scores = {}

for domain, conditions in rules.items():

    matched = 0

    for condition in conditions:

        if condition in facts:
            matched += 1

    score = int(
        matched /
        len(conditions)
        * 100
    )

    scores[domain] = score


print("\n" + "=" * 45)
print("Career Recommendation Report")
print("=" * 45)

for domain, score in scores.items():

    print(f"{domain}: {score}%")


best = max(
    scores,
    key=scores.get
)

print("\nRecommended Domain:")
print(best)

print("\nInference Process:")

for condition in rules[best]:

    if condition in facts:
        print("✓", condition)


save_report(name, scores)

print(
    "\nReport saved as career_report.txt"
)