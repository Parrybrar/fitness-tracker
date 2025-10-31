from __future__ import annotations

import json
import os
from dataclasses import asdict
from datetime import date
from typing import Optional, Tuple

from .models import WeekLog
from .utils.date_utils import iso_year_week


class WeeklyFileStorage:

	def __init__(self, data_dir: str) -> None:
		self.data_dir = data_dir

	def _week_filename(self, iso_year: int, iso_week: int) -> str:
		return os.path.join(self.data_dir, f"week_{iso_year}-W{iso_week:02d}.json")

	def load_week(self, iso_year: int, iso_week: int) -> WeekLog:
		path = self._week_filename(iso_year, iso_week)
		if not os.path.exists(path):
			return WeekLog(iso_year=iso_year, iso_week=iso_week)
		with open(path, "r", encoding="utf-8") as f:
			data = json.load(f)
		return WeekLog.from_dict(data)

	def save_week(self, week_log: WeekLog) -> None:
		os.makedirs(self.data_dir, exist_ok=True)
		path = self._week_filename(week_log.iso_year, week_log.iso_week)
		with open(path, "w", encoding="utf-8") as f:
			json.dump(week_log.to_dict(), f, indent=2, ensure_ascii=False)

	def load_week_for_date(self, on_date: date) -> WeekLog:
		year, week = iso_year_week(on_date)
		return self.load_week(year, week)

	def save_week_for_date(self, on_date: date, week_log: WeekLog) -> None:
		self.save_week(week_log)


