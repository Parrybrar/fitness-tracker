## Fitness Tracker Console App

### Description
Track daily activities, calorie intake, and sleep. Data is grouped and saved per ISO week as JSON files under `data/`.

### Requirements
- Python 3.9+

No third-party dependencies are required.

### Project Structure
- `main.py` – entry point (console UI)
- `fitness_tracker/` – core package
  - `models.py` – data models and serialization
  - `storage.py` – file-based weekly storage
  - `tracker.py` – business logic
  - `utils/date_utils.py` – date helpers
- `data/` – saved weekly JSON files

### Usage
```bash
python main.py
```

Follow the on-screen menu to:
- Record activity (name, minutes, optional calories burned)
- Record calorie intake
- Record sleep hours
- View day or week summaries

### Data Location
Weekly files are stored as `data/week_YYYY-Www.json` where `YYYY` is ISO year and `Www` is the ISO week number (e.g., `week_2025-W44.json`).

### GUI (Tkinter)
Run the GUI instead of the console:
```bash
python run_gui.py
```
The GUI provides tabs to record activities, calories, sleep, and to view day/week summaries.


