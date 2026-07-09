import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# Sahifa sozlamalari
st.set_page_config(
    page_title="Personal Finance Dashboard",
    page_icon="💰",
    layout="wide"
)


st.title("💰 Shaxsiy Moliyaviy Boshqaruv Paneli")

st.markdown("""
## 📖 Dataset haqida

Ushbu dataset 2020-yil 1-yanvardan 2024-yil 31-dekabrgacha bo'lgan
sun'iy (sintetik) moliyaviy tranzaksiyalarni o'z ichiga oladi.

### Dataset ustunlari
- 📅 **Date** – Tranzaksiya amalga oshirilgan sana.
- 📝 **Transaction Description** – Tranzaksiyaning qisqacha tavsifi.
- 🏷️ **Category** – Tranzaksiya kategoriyasi (Oziq-ovqat, Ijara, Kommunal xizmatlar, Ko'ngilochar xarajatlar, Maosh, Investitsiya va boshqalar).
- 💵 **Amount** – Pul miqdori.
- 🔄 **Type** – Tranzaksiya turi (Daromad yoki Xarajat).

### Loyihaning maqsadi
Ushbu dashboardning asosiy maqsadi:
- Daromad va xarajatlarni tahlil qilish;
- Xarajat odatlarini aniqlash;
- Oylik moliyaviy holatni kuzatish;
- Jamg'arma imkoniyatlarini ko'rsatish;
- Foydalanuvchiga moliyaviy qarorlar qabul qilishda yordam berish.
""")
# Datasetni yuklash
df = pd.read_csv("personal_finance.csv")
df["Date"] = pd.to_datetime(df["Date"])

# Jadvalni ko'rsatish
st.subheader("📋 Dataset")
st.dataframe(df)



st.info("""
Bu jadval foydalanuvchining barcha moliyaviy operatsiyalarini ko'rsatadi.
- Date – operatsiya sanasi
- Category – operatsiya turi
- Type – Income yoki Expense
- Amount – summa miqdori
""")

# Income va Expense
income = df[df["Type"] == "Income"]["Amount"].sum()
expense = df[df["Type"] == "Expense"]["Amount"].sum()
saving = income - expense

# KPI lar

col1, col2, col3 = st.columns(3)

col1.metric("💵 Total Income", f"${income}")
col2.metric("💸 Total Expense", f"${expense}")
col3.metric("🏦 Savings", f"${saving}")

st.write("""
Tushuntirish:
- Total Income – umumiy daromad.
- Total Expense – umumiy xarajat.
- Savings – daromad va xarajat orasidagi farq.
""")
st.divider()

# Category bo'yicha xarajatlar
expense_df = (
    df[df["Type"] == "Expense"]
    .groupby("Category")["Amount"]
    .sum()
    .reset_index()
)

st.subheader("📊 Expense by Category")

fig, ax = plt.subplots(figsize=(8, 5))
sns.barplot(
    data=expense_df,
    x="Category",
    y="Amount",
    ax=ax
)

plt.xticks(rotation=45)
st.pyplot(fig)




st.info("""
Bu diagramma xarajatlarning kategoriyalar bo'yicha taqsimlanishini ko'rsatadi.
Qaysi ustun baland bo'lsa, o'sha kategoriya bo'yicha xarajat ko'proq qilinganini bildiradi.
""")
# Income va Expense Pie Chart

st.subheader("🥧 Income vs Expense")

fig2, ax2 = plt.subplots()

ax2.pie(
    [income, expense],
    labels=["Income", "Expense"],
    autopct="%1.1f%%"
)

st.pyplot(fig2)


st.info("""
Pie Chart daromad va xarajatning umumiy ulushini ko'rsatadi.
Agar Expense qismi katta bo'lsa, foydalanuvchi ko'p xarajat qilayotganini bildiradi.
""")
# Savings Rate
if income > 0:
    saving_rate = (saving / income) * 100
else:
    saving_rate = 0

progress_value = max(0, min(100, int(saving_rate)))

st.progress(progress_value)
st.write(f"Saving Rate: {saving_rate:.2f}%")
if saving >= 0:
    st.success(f"💰 Savings: {saving}")
else:
    st.error(f"⚠️ Deficit: {abs(saving)}")
st.subheader("📈 Savings Rate")
st.progress(progress_value)
st.write(f"Saving Rate: {saving_rate:.2f}%")

st.info("""
Saving Rate – daromadning necha foizi tejab qolinayotganini ko'rsatadi.

Formula:
Savings Rate = ((Income - Expense) / Income) × 100
""")

# Filtr
st.sidebar.header("Filter")

selected_type = st.sidebar.selectbox(
    "Select Type",
    df["Type"].unique()
)

filtered_df = df[df["Type"] == selected_type]

st.subheader(f"📌 {selected_type} Transactions")
st.dataframe(filtered_df)

# Statistikalar
st.subheader("📊 Statistics")

st.write("Average Amount:", np.mean(df["Amount"]))
st.write("Median Amount:", np.median(df["Amount"]))
st.write("Maximum Amount:", np.max(df["Amount"]))
st.write("Minimum Amount:", np.min(df["Amount"]))



st.info("""
- Average – o'rtacha qiymat.
- Median – o'rtadagi qiymat.
- Maximum – eng katta summa.
- Minimum – eng kichik summa.
Bu ko'rsatkichlar foydalanuvchining moliyaviy holatini tahlil qilishga yordam beradi.
""")

st.divider()
st.header("📌 Overall Financial Summary")


st.subheader("💵 Daromad manbalari")

income_df = (
    df[df["Type"] == "Income"]
    .groupby("Category")["Amount"]
    .sum()
    .reset_index()
    .sort_values(by="Amount", ascending=False)
)

st.dataframe(income_df)

st.subheader("📊 Daromad kategoriyalari bo'yicha taqsimot")

fig3, ax3 = plt.subplots(figsize=(8, 5))

sns.barplot(
    data=income_df,
    x="Category",
    y="Amount",
    ax=ax3
)

plt.xticks(rotation=45)
st.pyplot(fig3)

st.info("""
Ushbu jadval va diagramma daromadlarning qaysi manbalardan ko'proq kelayotganini ko'rsatadi.

Masalan:
• Salary – asosiy ish haqi;
• Investment – investitsiyadan olingan daromad;
• Freelance – qo'shimcha ish yoki mustaqil loyihalardan tushgan daromad.

Eng baland ustun foydalanuvchining asosiy daromad manbasini bildiradi.
""")



if saving > 0:
    st.success(f"""
    💰 Sizning umumiy daromadingiz ${income} ni tashkil etdi.
    Xarajatlaringiz ${expense} bo'ldi.
    Natijada ${saving} miqdorida jamg'arma qoldingiz.

    Moliyaviy holatingiz yaxshi. Xarajatlar daromaddan kam va tejash darajasi ijobiy.
    """)
elif saving == 0:
    st.warning(f"""
    💵 Sizning daromadingiz va xarajatlaringiz teng (${income}).
    Siz hech qanday jamg'arma qilmadingiz.
    Kelajakda xarajatlarni kamaytirish yoki daromadni oshirish tavsiya etiladi.
    """)
else:
    st.error(f"""
    ⚠️ Sizning xarajatlaringiz (${expense}) daromadingizdan (${income}) ko'p.

    Natijada ${abs(saving)} miqdorida defitsit yuzaga kelgan.
    Eng ko'p xarajat qilingan kategoriyalarni tahlil qilib, keraksiz xarajatlarni kamaytirish tavsiya etiladi.
    """)

top_category = expense_df.loc[
    expense_df["Amount"].idxmax(),
    "Category"
]

top_amount = expense_df["Amount"].max()

st.write(
    f"📊 Eng ko'p xarajat qilingan kategoriya: {top_category} "
    f"(${top_amount})"
)

st.divider()

st.markdown("""
## 👥 Loyiha jamoasi

- 👩 Jasmina


📌 Ushbu loyiha Pandas, NumPy, Matplotlib, Seaborn va Streamlit texnologiyalari yordamida ishlab chiqildi.
""")