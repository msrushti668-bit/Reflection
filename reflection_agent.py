import json
import csv
from datetime import datetime, timedelta
import os

FILE_JSON = "reflections.json"
FILE_CSV = "reflections.csv"


class ReflectionAgent:
    def __init__(self):
        self.state = {}

    def ask_productivity(self):
        while True:
            ans = input("Was your day productive? (yes/no): ").lower()
            if ans in ["yes", "no"]:
                self.state["productive"] = ans
                return ans
            print("Invalid input.")

    def handle_yes(self):
        print("What helped your productivity?")
        print("1. Planning  2. Focus  3. Support")

        choice = input("Choose (1/2/3): ")
        mapping = {"1": "Planning", "2": "Focus", "3": "Support"}
        factor = mapping.get(choice, "Unknown")

        replicate = input("Replicate tomorrow? (yes/no): ").lower()

        if replicate == "yes":
            return f"Reuse {factor} strategy tomorrow."
        return "Identify improvement area."

    def handle_no(self):
        print("Biggest blocker?")
        print("1. Distractions  2. Lack of clarity  3. Low energy")

        choice = input("Choose (1/2/3): ")

        if choice == "1":
            print("Source?")
            print("1. Phone  2. Environment")
            sub = input("Choose (1/2): ")

            if sub == "1":
                return "Limit phone usage."
            return "Fix workspace."

        elif choice == "2":
            return "Plan top 3 priorities."

        elif choice == "3":
            return "Improve sleep & breaks."

        return "Invalid input"

    def get_score(self):
        while True:
            try:
                score = int(input("Productivity score (1–10): "))
                if 1 <= score <= 10:
                    return score
            except:
                pass
            print("Enter number between 1–10")

    # ---------- STORAGE ----------
    def save_data(self, record):
        # JSON
        if not os.path.exists(FILE_JSON):
            with open(FILE_JSON, "w") as f:
                json.dump([], f)

        with open(FILE_JSON, "r+") as f:
            data = json.load(f)
            data.append(record)
            f.seek(0)
            json.dump(data, f, indent=2)

        # CSV
        file_exists = os.path.isfile(FILE_CSV)

        with open(FILE_CSV, "a", newline="") as f:
            writer = csv.DictWriter(f, fieldnames=record.keys())

            if not file_exists:
                writer.writeheader()

            writer.writerow(record)

    # ---------- TREND ----------
    def show_trend(self):
        if not os.path.exists(FILE_JSON):
            return

        with open(FILE_JSON, "r") as f:
            data = json.load(f)

        last_7_days = datetime.now() - timedelta(days=7)

        scores = [
            d["score"]
            for d in data
            if datetime.fromisoformat(d["date"]) >= last_7_days
        ]

        if not scores:
            print("\nNo data for last 7 days.")
            return

        avg = sum(scores) / len(scores)

        print("\n--- 7 Day Trend ---")
        print(f"Entries: {len(scores)}")
        print(f"Average Score: {round(avg,2)}")

        if avg >= 7:
            print("Trend: Good 📈")
        elif avg >= 4:
            print("Trend: Moderate ⚖️")
        else:
            print("Trend: Needs improvement 📉")

    def run(self):
        prod = self.ask_productivity()

        if prod == "yes":
            insight = self.handle_yes()
        else:
            insight = self.handle_no()

        learning = input("One key learning: ")
        improvement = input("One improvement: ")
        score = self.get_score()

        record = {
            "date": datetime.now().isoformat(),
            "productive": prod,
            "insight": insight,
            "learning": learning,
            "next_action": improvement,
            "score": score,
        }

        self.save_data(record)

        print("\n--- Reflection Summary ---")
        print("Insight:", insight)
        print("Learning:", learning)
        print("Next Action:", improvement)
        print("Score:", score)

        self.show_trend()


if __name__ == "__main__":
    ReflectionAgent().run()
