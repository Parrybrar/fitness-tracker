from __future__ import annotations

from datetime import date
from typing import Optional, Tuple


def parse_date_input(raw: str) -> Optional[date]:

	try:
		y, m, d = raw.split("-")
		return date(int(y), int(m), int(d))
	except Exception:
		return None


def iso_year_week(on_date: date) -> Tuple[int, int]:

	iso = on_date.isocalendar()
	return iso.year, iso.week


