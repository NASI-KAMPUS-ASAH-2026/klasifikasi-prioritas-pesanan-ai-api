
import joblib
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
MODEL_PATH = BASE_DIR / "model" / "random_forest_nasikampus.pkl"

model = joblib.load(MODEL_PATH)

print("Model Random Forest berhasil dimuat!")