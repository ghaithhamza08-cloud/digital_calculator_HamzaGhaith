LogicLab Desktop UI

Run:
  python main.py

Requirements:
  Python 3 with Tkinter (usually included with standard Python on Windows).

Project layout:
  backend/   Your uploaded backend modules (copied without changing their logic)
  frontend/  Tkinter desktop interface
  main.py    Application launcher

Notes:
- UI uses your current backend module filenames and functions.
- Boolean expression evaluation and truth-table display are implemented in the UI layer
  because the uploaded boolean_algebra.py evaluate_expression function is incomplete.
- K-Map UI currently uses the KMAPs.py functions as uploaded. The uploaded backend
  currently generates maps from minterms only; Don't-care entry is shown but not yet
  wired into the backend.
