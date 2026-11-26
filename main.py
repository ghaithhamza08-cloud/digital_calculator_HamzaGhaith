from pathlib import Path
import sys
ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "backend"))
sys.path.insert(0, str(ROOT))
from frontend.main_window import LogicLabApp

if __name__ == "__main__":
    LogicLabApp().mainloop()
