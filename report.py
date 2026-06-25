def save_report(name, scores):

    with open("career_report.txt", "w") as file:

        file.write(
            "AI Career Recommendation Expert System\n"
        )

        file.write(
            "=====================================\n"
        )

        file.write(f"Name: {name}\n\n")

        for domain, score in scores.items():
            file.write(
                f"{domain}: {score}%\n"
            )