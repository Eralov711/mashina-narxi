# O'zbekistonda mashina narxi

Marka, model, yil, yurgan km va holatiga qarab ishlatilgan mashina narxini baholaydi.

| | MAE | Odatdagi xato | R² |
|---|---|---|---|
| Shu model va yil medianasi | $2 685 | 16.7% | 0.78 |
| **Gradient Boosting** | **$2 046** | **13.9%** | **0.88** |

Test: model ko'rmagan 10 580 ta mashina.

## Fayllar

- `mashina_narxi.ipynb`: tozalash, o'qitish va test, izohlar bilan
- `app.py`: Streamlit ilova
- `test_app.py`: tekshiruvlar

## Ishga tushirish

```bash
pip install -r requirements-dev.txt
pytest -q
streamlit run app.py
```

## Deploy: Streamlit Community Cloud

1. GitHub'da ochiq `mashina-narxi` repozitoriysini yarating va shu papkaning ichidagi fayllarni yuklang.
2. share.streamlit.io da **Create app** ni bosing.
3. Repozitoriy: `mashina-narxi`, branch: `main`, fayl: `app.py`. **Advanced settings** da Python 3.13 ni tanlang.

## Data va cheklovlar

- Data muallifi: Asror Kholmatov, [avto-narx](https://github.com/asrorKholmatov/avto-narx), OLX.uz e'lonlari, 2026-yil. Litsenziyasi ko'rsatilmagan, shuning uchun data bu yerga qo'shilmagan, notebook uni manbasidan yuklaydi.
- E'londagi narx, savdolashilgan narx emas. Avariya tarixi va komplektatsiya datada yo'q.
