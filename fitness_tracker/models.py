from __future__ import annotations

from dataclasses import dataclass, field, asdict
from typing import Dict, List, Optional


@dataclass
class Activity:

	name: str
	duration_minutes: int
	calories_burned: Optional[float] = None

	def to_dict(self) -> dict:
		return asdict(self)

	@staticmethod
	def from_dict(data: dict) -> "Activity":
		return Activity(
			name=data.get("name", "Activity"),
			duration_minutes=int(data.get("duration_minutes", 0)),
			calories_burned=(
				float(data["calories_burned"]) if data.get("calories_burned") is not None else None
			),
		)


@dataclass
class DayLog:

	date_iso: str
	activities: List[Activity] = field(default_factory=list)
	calories_intake: float = 0.0
	sleep_hours: float = 0.0

	def add_activity(self, activity: Activity) -> None:
		self.activities.append(activity)

	def add_calories(self, calories: float) -> None:
		self.calories_intake += max(0.0, calories)

	def set_sleep(self, hours: float) -> None:
		self.sleep_hours = max(0.0, hours)

	def summary(self) -> dict:
		total_minutes = sum(a.duration_minutes for a in self.activities)
		cal_burn = sum((a.calories_burned or 0.0) for a in self.activities)
		return {
			"date": self.date_iso,
			"num_activities": len(self.activities),
			"total_activity_minutes": total_minutes,
			"calories_intake": round(self.calories_intake, 2),
			"calories_burned": round(cal_burn, 2),
			"sleep_hours": round(self.sleep_hours, 2),
		}

	def to_dict(self) -> dict:
		return {
			"date_iso": self.date_iso,
			"activities": [a.to_dict() for a in self.activities],
			"calories_intake": self.calories_intake,
			"sleep_hours": self.sleep_hours,
		}

	@staticmethod
	def from_dict(data: dict) -> "DayLog":
		return DayLog(
			date_iso=data["date_iso"],
			activities=[Activity.from_dict(a) for a in data.get("activities", [])],
			calories_intake=float(data.get("calories_intake", 0.0)),
			sleep_hours=float(data.get("sleep_hours", 0.0)),
		)


@dataclass
class WeekLog:

	iso_year: int
	iso_week: int
	days: Dict[str, DayLog] = field(default_factory=dict)

	def get_or_create_day(self, date_iso: str) -> DayLog:
		if date_iso not in self.days:
			self.days[date_iso] = DayLog(date_iso)
		return self.days[date_iso]

	def to_dict(self) -> dict:
		return {
			"iso_year": self.iso_year,
			"iso_week": self.iso_week,
			"days": {k: v.to_dict() for k, v in sorted(self.days.items())},
		}

	@staticmethod
	def from_dict(data: dict) -> "WeekLog":
		return WeekLog(
			iso_year=int(data["iso_year"]),
			iso_week=int(data["iso_week"]),
			days={k: DayLog.from_dict(v) for k, v in data.get("days", {}).items()},
		)


