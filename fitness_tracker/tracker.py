from __future__ import annotations

from datetime import date
from typing import Dict

from .models import Activity, WeekLog
from .storage import WeeklyFileStorage
from .utils.date_utils import iso_year_week


class FitnessTracker:

	def __init__(self, data_dir: str) -> None:
		self.storage = WeeklyFileStorage(data_dir)

	def _get_week_log(self, on_date: date) -> WeekLog:
		return self.storage.load_week_for_date(on_date)

	def _save_week_log(self, on_date: date, week_log: WeekLog) -> None:
		self.storage.save_week_for_date(on_date, week_log)

	def record_activity(self, on_date: date, name: str, duration_minutes: int, calories_burned: float | None) -> None:
		week_log = self._get_week_log(on_date)
		day = week_log.get_or_create_day(on_date.isoformat())
		day.add_activity(Activity(name=name, duration_minutes=max(0, duration_minutes), calories_burned=calories_burned))
		self._save_week_log(on_date, week_log)

	def record_calories(self, on_date: date, calories: float) -> None:
		week_log = self._get_week_log(on_date)
		day = week_log.get_or_create_day(on_date.isoformat())
		day.add_calories(calories)
		self._save_week_log(on_date, week_log)

	def record_sleep(self, on_date: date, hours: float) -> None:
		week_log = self._get_week_log(on_date)
		day = week_log.get_or_create_day(on_date.isoformat())
		day.set_sleep(hours)
		self._save_week_log(on_date, week_log)

	def get_day_summary(self, on_date: date) -> Dict[str, float | int | str]:
		week_log = self._get_week_log(on_date)
		day = week_log.days.get(on_date.isoformat())
		if not day:
			return {
				"date": on_date.isoformat(),
				"num_activities": 0,
				"total_activity_minutes": 0,
				"calories_intake": 0.0,
				"calories_burned": 0.0,
				"sleep_hours": 0.0,
			}
		return day.summary()

	def get_week_summary_for_date(self, on_date: date) -> Dict[str, float | int]:
		year, week = iso_year_week(on_date)
		week_log = self._get_week_log(on_date)

		num_activities = 0
		total_minutes = 0
		cal_in = 0.0
		cal_burn = 0.0
		tracked_sleep_days = 0
		total_sleep = 0.0
		for day in week_log.days.values():
			num_activities += len(day.activities)
			total_minutes += sum(a.duration_minutes for a in day.activities)
			cal_in += day.calories_intake
			cal_burn += sum((a.calories_burned or 0.0) for a in day.activities)
			if day.sleep_hours > 0:
				tracked_sleep_days += 1
				total_sleep += day.sleep_hours

		avg_sleep = (total_sleep / tracked_sleep_days) if tracked_sleep_days else 0.0
		return {
			"iso_year": year,
			"iso_week": week,
			"days_tracked": len(week_log.days),
			"num_activities": num_activities,
			"total_activity_minutes": total_minutes,
			"calories_intake": round(cal_in, 2),
			"calories_burned": round(cal_burn, 2),
			"avg_sleep_hours": round(avg_sleep, 2),
		}


