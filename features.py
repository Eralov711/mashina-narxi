"""Model kutadigan ustunlarni tayyorlaydi. Notebook ham, ilova ham shu fayldan foydalanadi."""
import numpy as np

KIRISH = ["brand", "model", "year", "mileage_km", "engine_l", "fuel_type", "transmission",
          "body_type", "color", "condition", "owners", "region"]
TOIFALI = ["marka_model", "brand", "fuel_type", "transmission", "body_type", "color", "region"]
SONLI = ["year", "km", "motor", "holat", "owners"]
HOLAT = {"Needs repair": 0, "Average": 1, "Good": 2, "Excellent": 3, "New": 4}


def ustun_yasa(X):
    X = X[KIRISH].copy()
    eski = X["year"] <= 2023
    km = X["mileage_km"].astype(float)
    km = km.mask(eski & km.between(1, 999), km * 1000)      # "200" = 200 ming km
    km = km.mask(eski & (X["mileage_km"] == 0))             # eski mashinada 0 km: noma'lum
    X["km"] = km.mask(km > 700_000)
    X["motor"] = X["engine_l"].mask((X["engine_l"] <= 0) & (X["fuel_type"] != "Electric"))
    X["holat"] = X["condition"].map(HOLAT)
    X["marka_model"] = X["brand"] + " " + X["model"]
    return X[TOIFALI + SONLI]
