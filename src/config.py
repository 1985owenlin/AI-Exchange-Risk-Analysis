from pathlib import Path

# 專案根目錄
BASE_DIR = Path(__file__).resolve().parent.parent

# 資料夾
DATA_DIR = BASE_DIR / "data"
CHART_DIR = BASE_DIR / "charts"
REPORT_DIR = BASE_DIR / "reports"

# 建立資料夾(若不存在)
DATA_DIR.mkdir(exist_ok=True)
CHART_DIR.mkdir(exist_ok=True)
REPORT_DIR.mkdir(exist_ok=True)