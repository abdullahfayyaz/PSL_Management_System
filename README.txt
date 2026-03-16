=========================================================
PSL Management System - Python OOP Project
=========================================================

Overview:
This project is a simplified Object-Oriented simulation of the Pakistan Super League (PSL). It manages franchises, players, coaching staff, venues, and match simulations using core Python 3 OOP principles.

Prerequisites:
- Python 3.6 or higher must be installed.
- No external libraries (like pandas or numpy) are required. The project exclusively uses Python's standard library (os, sys, random).

Recommended Directory Structure:
psl_project/
├── main.py
├── psl.py
├── franchise.py
├── player.py
├── coaching_staff.py
├── match.py
├── venue.py
└── data/
    ├── players.txt
    ├── coaching_staff.txt
    └── venues.txt

How to Run (Windows, Mac, & Linux):
1. Open your terminal or command prompt.
2. (Optional but recommended) Create and activate a virtual environment:
   - Mac/Linux: `python3 -m venv venv` then `source venv/bin/activate`
   - Windows: `python -m venv venv` then `venv\Scripts\activate`
3. Navigate to the root project folder (psl_project/)
   *Note: Do not run the script from inside the data/ subfolder, or you will get a ModuleNotFoundError*
4. Run the main script by executing:
   `python main.py` (or `python3 main.py` on macOS/Linux) 

Features:
- View all parsed franchises, squads, and venues.
- Simulate a full round-robin group stage.
- View an automatically sorted Points Table (by Points, then NRR).
- Identify the season's top scorer and top wicket-taker.