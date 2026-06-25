from rules import rules


facts=[]


def ask(question):

    answer=input(question).lower()

    return answer=="yes"



print("=== AI Career Recommendation Expert System ===")


if ask("Do you enjoy mathematics? (yes/no): "):
    facts.append("likes_math")


if ask("Do you enjoy coding? (yes/no): "):
    facts.append("likes_coding")


if ask("Do you enjoy designing? (yes/no): "):
    facts.append("likes_design")


if ask("Do you enjoy websites? (yes/no): "):
    facts.append("likes_web")


if ask("Do you enjoy data analysis? (yes/no): "):
    facts.append("likes_data")


if ask("Do you enjoy security topics? (yes/no): "):
    facts.append("likes_security")


print("\nInference Process:")

found=False


for rule in rules:

    if all(
        condition in facts
        for condition
        in rule["conditions"]
    ):

        print(
            f"Matched → {rule['conditions']}"
        )

        print(
            f"\nRecommended Domain: {rule['result']}"
        )

        found=True


if not found:

    print(
        "\nNo recommendation found."
    )