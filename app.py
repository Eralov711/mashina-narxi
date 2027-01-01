import streamlit as st

from bashorat import narx_top, yukla

_, meta = yukla()
markalar = meta["markalar"]

YOQILGI = {"Gas-Petrol": "Gaz va benzin", "Petrol": "Benzin", "Diesel": "Dizel", "Hybrid": "Gibrid", "Electric": "Elektr", "Other": "Boshqa"}
KAROBKA = {"Manual": "Mexanika", "Automatic": "Avtomat", "Other": "Boshqa"}
HOLAT = {"New": "Yangi", "Excellent": "A'lo", "Good": "Yaxshi", "Average": "O'rtacha", "Needs repair": "Ta'mir kerak"}
KUZOV = {"Sedan": "Sedan", "Hatchback": "Xetchbek", "Wagon": "Universal", "SUV": "Yo'ltanlamas", "Crossover": "Krossover", "Minivan": "Miniven",
         "Pickup": "Pikap", "Coupe": "Kupe", "Convertible": "Kabriolet", "Other": "Boshqa"}
RANG = {"White": "Oq", "Black": "Qora", "Gray": "Kulrang", "Asphalt": "Mokriy asfalt", "Silver": "Kumush", "Blue": "Ko'k", "Red": "Qizil",
        "Beige": "Bej", "Green": "Yashil", "Yellow": "Sariq", "Brown": "Jigarrang", "Light Blue": "Havorang", "Cherry": "Olcha", "Gold": "Oltin"}
VILOYAT = {"Tashkent": "Toshkent", "Samarkand": "Samarqand", "Bukhara": "Buxoro", "Kashkadarya": "Qashqadaryo", "Fergana": "Farg'ona", "Navoi": "Navoiy",
           "Khorezm": "Xorazm", "Jizzakh": "Jizzax", "Surkhandarya": "Surxondaryo", "Karakalpakstan": "Qoraqalpog'iston", "Andijan": "Andijon",
           "Namangan": "Namangan", "Syrdarya": "Sirdaryo"}


def pul(x):
    return f"\\${x:,.0f}".replace(",", " ")


def tanla(joy, nom, lugat, boshlangich, key):
    kalitlar = list(lugat)
    return joy.selectbox(nom, kalitlar, index=kalitlar.index(boshlangich), format_func=lugat.get, key=key)


st.set_page_config(page_title="Mashina narxi", page_icon=":material/directions_car:")
st.title("Mashina narxi")
st.caption("O'zbekistondagi 2026-yilgi OLX.uz e'lonlarida o'qitilgan. E'londagi narxni baholaydi, savdolashilgan narxni emas.")

a, b = st.columns(2)
nomlar = sorted(markalar, key=lambda m: -sum(x["soni"] for x in markalar[m].values()))
marka = a.selectbox("Marka", nomlar)
modellar = sorted(markalar[marka], key=lambda m: -markalar[marka][m]["soni"])
model = b.selectbox("Model", modellar, index=modellar.index("Cobalt") if marka == "Chevrolet" else 0, key=f"model-{marka}",
                    format_func=lambda m: "Boshqa model" if m == "Other" else m)
x = markalar[marka][model]
kalit = f"{marka}-{model}"  # model almashsa, quyidagi maydonlar o'sha modelga mos qiymatdan boshlanadi

a, b = st.columns(2)
yil = a.number_input("Yili", x["yil"][0], x["yil"][1], x["yil_kop"], key=f"yil-{kalit}")
km = b.number_input("Yurgani, km", 0, 700_000, 60_000 if yil < 2026 else 0, step=5_000, key=f"km-{kalit}", help="To'liq yozing: 60 ming bo'lsa, 60000")
a, b = st.columns(2)
holat = tanla(a, "Holati", HOLAT, "Good", f"holat-{kalit}")
karobka = tanla(b, "Karobka", KAROBKA, x["karobka"], f"karobka-{kalit}")

with st.expander("Qo'shimcha: motor, yoqilg'i, rang, viloyat"):
    a, b = st.columns(2)
    yoqilgi = tanla(a, "Yoqilg'i", YOQILGI, x["yoqilgi"], f"yoqilgi-{kalit}")
    motor = 0.0 if yoqilgi == "Electric" or not x["motor"] else b.selectbox("Motor, litr", x["motor"], index=x["motor"].index(x["motor_kop"]), key=f"motor-{kalit}")
    a, b = st.columns(2)
    kuzov = tanla(a, "Kuzov", KUZOV, x["kuzov"], f"kuzov-{kalit}")
    rang = tanla(b, "Rangi", RANG, "White", f"rang-{kalit}")
    a, b = st.columns(2)
    viloyat = tanla(a, "Viloyat", VILOYAT, "Tashkent", f"viloyat-{kalit}")
    egalar = b.selectbox("Nechanchi egasi", [1, 2, 3, 4], key=f"ega-{kalit}", format_func=lambda n: "4 va undan ko'p" if n == 4 else str(n))

if yil <= 2023 and km < 1000:
    st.error("Bu yoshdagi mashina uchun yurgani juda kam. Kilometrni to'liq yozing, masalan 60000.")
    st.stop()

n = narx_top(brand=marka, model=model, year=yil, mileage_km=km, engine_l=motor, fuel_type=yoqilgi, transmission=karobka, body_type=kuzov,
             color=rang, condition=holat, owners=egalar, region=viloyat)

with st.container(border=True):
    st.metric("Taxminiy narx", pul(n["narx"]).replace("\\", ""))
    st.write(f"Ko'pincha **{pul(n['past'])}** dan **{pul(n['yuqori'])}** gacha.")
    if str(yil) in x["mediana"]:
        med, soni = x["mediana"][str(yil)]
        st.write(f"Solishtirish uchun: {yil}-yilgi {marka} {model} e'lonlarining medianasi {pul(med)} ({soni} ta e'lon).")

if x["soni"] < 50:
    st.warning(f"Bu modeldan atigi {x['soni']} ta e'lon bor, natija taxminiyroq.")

t, bl = meta["test"], meta["baseline"]
with st.expander("Model qanchalik aniq?"):
    st.write(
        f"Model ko'rmagan {meta['test_soni']:,} ta mashinada odatdagi xato **{t['Odatdagi xato, %']:.0f}%**, o'rtacha xato **{pul(t['MAE, $'])}**. ".replace("10,", "10 ")
        + f"Shu model va yil medianasi bilan hisoblansa, o'rtacha xato {pul(bl['MAE, $'])} bo'ladi. "
        "Arzon eski mashinalarda (5 ming dollargacha) xato kattaroq, 20% atrofida. Avariya tarixi va komplektatsiya hisobga olinmagan."
    )
st.caption("Data: Asror Kholmatov, [avto-narx](https://github.com/asrorKholmatov/avto-narx)")
