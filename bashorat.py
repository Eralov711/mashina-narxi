"""Modelni ochish va narxni hisoblash."""
import json
from functools import lru_cache
from pathlib import Path

import joblib
import pandas as pd

PAPKA = Path(__file__).parent


@lru_cache
def yukla():
    model = joblib.load(PAPKA / "model" / "mashina_narxi.joblib")
    meta = json.loads((PAPKA / "model" / "meta.json").read_text(encoding="utf8"))
    return model, meta


def narx_top(**mashina):
    model, meta = yukla()
    narx = float(model.predict(pd.DataFrame([mashina]))[0])
    return {"narx": round(narx, -1), "past": round(narx * meta["past"], -1), "yuqori": round(narx * meta["yuqori"], -1)}
