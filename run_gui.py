import os
import tkinter as tk

from fitness_tracker.gui import FitnessTrackerGUI


def main() -> None:

	os.makedirs("data", exist_ok=True)
	root = tk.Tk()
	FitnessTrackerGUI(root, data_dir="data")
	root.mainloop()


if __name__ == "__main__":
	main()


