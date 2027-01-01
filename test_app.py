"""Deploydan oldin: pytest -q"""
from streamlit.testing.v1 import AppTest

from bashorat import narx_top, yukla

COBALT = dict(brand="Chevrolet", model="Cobalt", year=2021, mileage_km=60000, engine_l=1.5, fuel_type="Gas-Petrol", transmission="Automatic",
              body_type="Sedan", color="White", condition="Good", owners=1, region="Tashkent")
narx = lambda **k: narx_top(**{**COBALT, **k})["narx"]


def test_mantiq():
    # Yil va km birga: bir xil yurgan 2021 va 2024 Cobalt datada ham deyarli bir narxda, shuning uchun yilni yolg'iz sinamaymiz
    assert narx(year=2025, mileage_km=10_000) > narx() > narx(year=2013, mileage_km=200_000)
    assert narx(mileage_km=30_000) > narx(mileage_km=250_000)     # kam yurgani qimmatroq
    assert narx(condition="Excellent") > narx(condition="Needs repair")


def test_km_xatosi_tuzatiladi():
    assert narx(mileage_km=200) == narx(mileage_km=200_000)       # "200" = 200 ming


def test_notanish_model_ham_ishlaydi():
    assert 300 < narx(brand="Yangi marka", model="X1") < 500_000


def test_sahifa():
    at = AppTest.from_file("app.py", default_timeout=60).run()
    assert not at.exception and at.metric[0].value.startswith("$")
    for marka in list(yukla()[1]["markalar"])[:46]:
        at.selectbox[0].set_value(marka).run()
        assert not at.exception and at.metric, marka
