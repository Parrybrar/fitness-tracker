from __future__ import annotations

import tkinter as tk
from tkinter import ttk, messagebox
from datetime import date

from .tracker import FitnessTracker
from .utils.date_utils import parse_date_input


class FitnessTrackerGUI:

	def __init__(self, root: tk.Tk, data_dir: str = "data") -> None:
		self.root = root
		self.root.title("Fitness Tracker")
		self.tracker = FitnessTracker(data_dir=data_dir)

		notebook = ttk.Notebook(root)
		notebook.pack(fill=tk.BOTH, expand=True)

		self._build_activity_tab(notebook)
		self._build_calories_tab(notebook)
		self._build_sleep_tab(notebook)
		self._build_day_summary_tab(notebook)
		self._build_week_summary_tab(notebook)

	def _date_field(self, parent: tk.Widget) -> tuple[tk.Entry, tk.Label]:

		lbl = ttk.Label(parent, text=f"Date (YYYY-MM-DD), default {date.today().isoformat()}")
		lbl.pack(anchor=tk.W, pady=(0, 2))
		entry = ttk.Entry(parent)
		entry.pack(fill=tk.X)
		return entry, lbl

	def _get_date_from_entry(self, entry: tk.Entry) -> date:

		raw = entry.get().strip()
		if not raw:
			return date.today()
		parsed = parse_date_input(raw)
		if not parsed:
			raise ValueError("Invalid date format")
		return parsed

	def _build_activity_tab(self, notebook: ttk.Notebook) -> None:

		frame = ttk.Frame(notebook, padding=12)
		notebook.add(frame, text="Activity")

		self.activity_date_entry, _ = self._date_field(frame)

		name_lbl = ttk.Label(frame, text="Activity name")
		name_lbl.pack(anchor=tk.W, pady=(8, 2))
		self.activity_name_entry = ttk.Entry(frame)
		self.activity_name_entry.pack(fill=tk.X)

		min_lbl = ttk.Label(frame, text="Duration (minutes)")
		min_lbl.pack(anchor=tk.W, pady=(8, 2))
		self.activity_minutes_entry = ttk.Entry(frame)
		self.activity_minutes_entry.pack(fill=tk.X)

		cal_lbl = ttk.Label(frame, text="Calories burned (optional)")
		cal_lbl.pack(anchor=tk.W, pady=(8, 2))
		self.activity_calories_entry = ttk.Entry(frame)
		self.activity_calories_entry.pack(fill=tk.X)

		submit_btn = ttk.Button(frame, text="Save Activity", command=self._save_activity)
		submit_btn.pack(pady=12)

	def _save_activity(self) -> None:

		try:
			on_date = self._get_date_from_entry(self.activity_date_entry)
			name = self.activity_name_entry.get().strip() or "Activity"
			minutes = int(self.activity_minutes_entry.get().strip())
			cal_raw = self.activity_calories_entry.get().strip()
			calories_burned = float(cal_raw) if cal_raw else None
			self.tracker.record_activity(on_date, name, minutes, calories_burned)
			messagebox.showinfo("Saved", "Activity recorded.")
		except ValueError:
			messagebox.showerror("Error", "Please enter valid numbers and date.")

	def _build_calories_tab(self, notebook: ttk.Notebook) -> None:

		frame = ttk.Frame(notebook, padding=12)
		notebook.add(frame, text="Calories")

		self.calories_date_entry, _ = self._date_field(frame)

		cal_lbl = ttk.Label(frame, text="Calories intake")
		cal_lbl.pack(anchor=tk.W, pady=(8, 2))
		self.calories_entry = ttk.Entry(frame)
		self.calories_entry.pack(fill=tk.X)

		submit_btn = ttk.Button(frame, text="Save Calories", command=self._save_calories)
		submit_btn.pack(pady=12)

	def _save_calories(self) -> None:

		try:
			on_date = self._get_date_from_entry(self.calories_date_entry)
			calories = float(self.calories_entry.get().strip())
			self.tracker.record_calories(on_date, calories)
			messagebox.showinfo("Saved", "Calories recorded.")
		except ValueError:
			messagebox.showerror("Error", "Please enter a valid number and date.")

	def _build_sleep_tab(self, notebook: ttk.Notebook) -> None:

		frame = ttk.Frame(notebook, padding=12)
		notebook.add(frame, text="Sleep")

		self.sleep_date_entry, _ = self._date_field(frame)

		hours_lbl = ttk.Label(frame, text="Sleep hours")
		hours_lbl.pack(anchor=tk.W, pady=(8, 2))
		self.sleep_entry = ttk.Entry(frame)
		self.sleep_entry.pack(fill=tk.X)

		submit_btn = ttk.Button(frame, text="Save Sleep", command=self._save_sleep)
		submit_btn.pack(pady=12)

	def _save_sleep(self) -> None:

		try:
			on_date = self._get_date_from_entry(self.sleep_date_entry)
			hours = float(self.sleep_entry.get().strip())
			self.tracker.record_sleep(on_date, hours)
			messagebox.showinfo("Saved", "Sleep recorded.")
		except ValueError:
			messagebox.showerror("Error", "Please enter a valid number and date.")

	def _build_day_summary_tab(self, notebook: ttk.Notebook) -> None:

		frame = ttk.Frame(notebook, padding=12)
		notebook.add(frame, text="Day Summary")

		self.day_summary_date_entry, _ = self._date_field(frame)
		btn = ttk.Button(frame, text="Load Day Summary", command=self._load_day_summary)
		btn.pack(pady=8)
		self.day_summary_text = tk.Text(frame, height=10)
		self.day_summary_text.pack(fill=tk.BOTH, expand=True)

	def _load_day_summary(self) -> None:

		try:
			on_date = self._get_date_from_entry(self.day_summary_date_entry)
			s = self.tracker.get_day_summary(on_date)
			text = (
				f"Date: {s['date']}\n"
				f"Activities: {s['num_activities']} (minutes: {s['total_activity_minutes']})\n"
				f"Calories intake: {s['calories_intake']}\n"
				f"Calories burned: {s['calories_burned']}\n"
				f"Sleep hours: {s['sleep_hours']}\n"
			)
			self.day_summary_text.delete("1.0", tk.END)
			self.day_summary_text.insert(tk.END, text)
		except ValueError:
			messagebox.showerror("Error", "Invalid date.")

	def _build_week_summary_tab(self, notebook: ttk.Notebook) -> None:

		frame = ttk.Frame(notebook, padding=12)
		notebook.add(frame, text="Week Summary")

		self.week_summary_date_entry, _ = self._date_field(frame)
		btn = ttk.Button(frame, text="Load Week Summary", command=self._load_week_summary)
		btn.pack(pady=8)
		self.week_summary_text = tk.Text(frame, height=10)
		self.week_summary_text.pack(fill=tk.BOTH, expand=True)

	def _load_week_summary(self) -> None:

		try:
			on_date = self._get_date_from_entry(self.week_summary_date_entry)
			s = self.tracker.get_week_summary_for_date(on_date)
			text = (
				f"ISO Week: {s['iso_year']}-W{s['iso_week']:02d}\n"
				f"Days tracked: {s['days_tracked']}\n"
				f"Total activities: {s['num_activities']}\n"
				f"Total minutes: {s['total_activity_minutes']}\n"
				f"Calories intake: {s['calories_intake']}\n"
				f"Calories burned: {s['calories_burned']}\n"
				f"Average sleep hours: {s['avg_sleep_hours']:.2f}\n"
			)
			self.week_summary_text.delete("1.0", tk.END)
			self.week_summary_text.insert(tk.END, text)
		except ValueError:
			messagebox.showerror("Error", "Invalid date.")


