import os
from datetime import date

from fitness_tracker.tracker import FitnessTracker
from fitness_tracker.utils.date_utils import parse_date_input


def clear_screen() -> None:

	os.system("cls" if os.name == "nt" else "clear")


def prompt_date(default_today: date) -> date:

	raw = input(f"Date [YYYY-MM-DD] (default {default_today.isoformat()}): ").strip()
	if not raw:
		return default_today
	parsed = parse_date_input(raw)
	if not parsed:
		print("Invalid date. Using today's date.")
		return default_today
	return parsed


def input_float(prompt: str, minimum: float | None = None) -> float:

	while True:
		raw = input(prompt).strip()
		try:
			value = float(raw)
		except ValueError:
			print("Please enter a number.")
			continue
		if minimum is not None and value < minimum:
			print(f"Value must be >= {minimum}.")
			continue
		return value


def input_int(prompt: str, minimum: int | None = None) -> int:

	while True:
		raw = input(prompt).strip()
		try:
			value = int(raw)
		except ValueError:
			print("Please enter a whole number.")
			continue
		if minimum is not None and value < minimum:
			print(f"Value must be >= {minimum}.")
			continue
		return value


def main() -> None:

	tracker = FitnessTracker(data_dir="data")
	os.makedirs("data", exist_ok=True)

	while True:
		print("\n=== Fitness Tracker ===")
		print("1) Record activity")
		print("2) Record calorie intake")
		print("3) Record sleep hours")
		print("4) View day summary")
		print("5) View week summary")
		print("6) Clear screen")
		print("0) Exit")

		choice = input("Choose an option: ").strip()

		if choice == "1":
			today = date.today()
			on_date = prompt_date(today)
			name = input("Activity name: ").strip() or "Activity"
			minutes = input_int("Duration (minutes): ", minimum=0)
			calories_raw = input("Calories burned (optional, blank to skip): ").strip()
			calories_burned = None
			if calories_raw:
				try:
					calories_burned = float(calories_raw)
				except ValueError:
					print("Ignored invalid calories burned value.")
			tracker.record_activity(on_date, name, minutes, calories_burned)
			print("Activity recorded.")

		elif choice == "2":
			today = date.today()
			on_date = prompt_date(today)
			calories = input_float("Calories intake: ", minimum=0)
			tracker.record_calories(on_date, calories)
			print("Calories recorded.")

		elif choice == "3":
			today = date.today()
			on_date = prompt_date(today)
			hours = input_float("Sleep hours: ", minimum=0)
			tracker.record_sleep(on_date, hours)
			print("Sleep recorded.")

		elif choice == "4":
			today = date.today()
			on_date = prompt_date(today)
			summary = tracker.get_day_summary(on_date)
			print("\n--- Day Summary ---")
			print(f"Date: {on_date.isoformat()}")
			print(f"Activities: {summary['num_activities']} (minutes: {summary['total_activity_minutes']})")
			print(f"Calories intake: {summary['calories_intake']}")
			print(f"Calories burned: {summary['calories_burned']}")
			print(f"Sleep hours: {summary['sleep_hours']}")

		elif choice == "5":
			today = date.today()
			on_date = prompt_date(today)
			summary = tracker.get_week_summary_for_date(on_date)
			print("\n--- Week Summary ---")
			print(f"ISO Week: {summary['iso_year']}-W{summary['iso_week']:02d}")
			print(f"Days tracked: {summary['days_tracked']}")
			print(f"Total activities: {summary['num_activities']}")
			print(f"Total minutes: {summary['total_activity_minutes']}")
			print(f"Calories intake: {summary['calories_intake']}")
			print(f"Calories burned: {summary['calories_burned']}")
			print(f"Average sleep hours: {summary['avg_sleep_hours']:.2f}")

		elif choice == "6":
			clear_screen()

		elif choice == "0":
			print("Goodbye!")
			break

		else:
			print("Invalid choice. Try again.")


if __name__ == "__main__":
	main()


