import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# =========================
# PAGE CONFIG
# =========================
st.set_page_config(
    page_title="E-Commerce Customer Segmentation",
    page_icon="🛒",
    layout="wide",
    initial_sidebar_state="expanded"
)

# =========================
# LOAD DATASET
# =========================
try:
    df = pd.read_csv("data.csv", encoding="latin1")
except:
    st.error("❌ File data.csv tidak ditemukan")
    st.stop()

# =========================
# FILTER NEGARA
# =========================
if "Country" in df.columns:

    country_option = st.sidebar.selectbox(
        "🌍 Pilih Negara",
        ["All"] + list(df["Country"].dropna().unique())
    )

    if country_option != "All":
        df = df[df["Country"] == country_option]

# =========================
# CSS PREMIUM WOW
# =========================
st.markdown("""
<style>

/* IMPORT FONT */
@import url('https://fonts.googleapis.com/css2?family=Poppins:wght@300;400;500;600;700&display=swap');

html, body, [class*="css"] {
    font-family: 'Poppins', sans-serif;
}

/* BACKGROUND */
.stApp {
    background:
        linear-gradient(135deg,#eef2ff,#f8fafc,#dbeafe);
    background-size: 400% 400%;
    animation: gradientBG 12s ease infinite;
}

@keyframes gradientBG {
    0% {background-position:0% 50%}
    50% {background-position:100% 50%}
    100% {background-position:0% 50%}
}

/* HEADER */
.main-title {
    text-align: center;
    padding: 45px;
    border-radius: 28px;
    background: linear-gradient(135deg,#0f172a,#1e40af,#3b82f6);
    color: white;
    margin-bottom: 30px;
    box-shadow: 0 15px 40px rgba(37,99,235,0.3);
    animation: fadeIn 1s ease;
}

.main-title h1 {
    font-size: 48px;
    font-weight: 700;
}

.main-title p {
    font-size: 18px;
    opacity: 0.9;
}

/* SIDEBAR */
[data-testid="stSidebar"] {
    background: linear-gradient(180deg,#020617,#0f172a,#1e293b);
}

[data-testid="stSidebar"] * {
    color: white;
}

/* METRIC CARD */
[data-testid="metric-container"] {
    background: rgba(255,255,255,0.92);
    border-radius: 22px;
    padding: 20px;
    border: 1px solid rgba(255,255,255,0.4);
    box-shadow: 0 8px 25px rgba(0,0,0,0.08);
    transition: all 0.3s ease;
}

[data-testid="metric-container"]:hover {
    transform: translateY(-6px);
    box-shadow: 0 15px 35px rgba(59,130,246,0.18);
}

/* CUSTOM BOX */
.custom-box {
    background: rgba(255,255,255,0.9);
    backdrop-filter: blur(12px);
    border-radius: 24px;
    padding: 28px;
    margin-bottom: 24px;
    border: 1px solid rgba(255,255,255,0.3);
    box-shadow: 0 10px 30px rgba(0,0,0,0.06);
    transition: 0.3s;
}

.custom-box:hover {
    transform: translateY(-5px);
}

/* BUTTON */
.stButton > button {
    width: 100%;
    border-radius: 15px;
    border: none;
    padding: 14px;
    font-size: 16px;
    font-weight: 600;
    color: white;
    background: linear-gradient(90deg,#2563eb,#3b82f6,#60a5fa);
    box-shadow: 0 8px 20px rgba(37,99,235,0.25);
    transition: 0.3s;
}

.stButton > button:hover {
    transform: scale(1.02);
}

/* TABLE */
[data-testid="stDataFrame"] {
    border-radius: 18px;
    overflow: hidden;
    border: 1px solid #bfdbfe;
}

/* FOOTER */
.footer {
    text-align:center;
    color:#475569;
    padding-top:35px;
    font-size:14px;
}

/* ANIMATION */
@keyframes fadeIn {
    from {
        opacity: 0;
        transform: translateY(-10px);
    }
    to {
        opacity: 1;
        transform: translateY(0);
    }
}

/* SCROLLBAR */
::-webkit-scrollbar {
    width: 10px;
}

::-webkit-scrollbar-track {
    background: #e0e7ff;
}

::-webkit-scrollbar-thumb {
    background: linear-gradient(#2563eb,#60a5fa);
    border-radius: 10px;
}

/* SUBHEADER */
h3 {
    color: #1e3a8a;
    font-weight: 700;
}

/* ALERT BOX */
.stAlert {
    border-radius: 18px;
}

/* HOVER EFFECT */
.element-container:hover {
    transition: 0.3s;
}

/* CHART AREA */
canvas {
    border-radius: 15px !important;
}
</style>
""", unsafe_allow_html=True)

# =========================
# HEADER
# =========================
st.markdown("""
<div class="main-title">
    <h1>🛒 E-Commerce Customer Segmentation</h1>
    <p>Dashboard Data Mining untuk Analisis Customer E-Commerce</p>
</div>
""", unsafe_allow_html=True)

# =========================
# SIDEBAR MENU
# =========================
st.sidebar.title("📌 Navigation Menu")

menu = st.sidebar.radio(
    "Pilih Halaman",
    [
        "🏠 Home",
        "📊 Dataset Overview",
        "🤖 Prediction / Analysis",
        "📈 Visualization",
        "ℹ️ About"
    ]
)

# =========================
# HOME
# =========================
if menu == "🏠 Home":

    st.header("🏠 Home Dashboard")

    st.markdown("""
    <div class="custom-box">
    <h3>📌 Dashboard Overview</h3>
    <p>
    Dashboard ini digunakan untuk menganalisis pola transaksi customer
    berdasarkan dataset E-Commerce menggunakan teknik data mining,
    visualisasi data, dan analisis sederhana.
    </p>
    </div>
    """, unsafe_allow_html=True)

    # METRIC
    col1, col2, col3 = st.columns(3)

    col1.metric("Jumlah Data", f"{len(df):,}")
    col2.metric("Jumlah Kolom", len(df.columns))
    col3.metric("Rata-rata Quantity", round(df["Quantity"].mean(), 2))

    st.write("")

    col4, col5, col6 = st.columns(3)

    col4.metric(
        "📦 Total Quantity",
        f"{df['Quantity'].sum():,}"
    )

    col5.metric(
        "💰 Avg Unit Price",
        round(df["UnitPrice"].mean(), 2)
    )

    if "Country" in df.columns:
        col6.metric(
            "🌍 Jumlah Negara",
            df["Country"].nunique()
        )

    st.write("")

    # KPI TAMBAHAN
    col7, col8, col9 = st.columns(3)

    total_revenue = (df["Quantity"] * df["UnitPrice"]).sum()

    col7.metric(
        "💵 Total Revenue",
        f"${round(total_revenue,2):,}"
    )

    if "InvoiceNo" in df.columns:
        col8.metric(
            "🧾 Total Invoice",
            f"{df['InvoiceNo'].nunique():,}"
        )

    if "CustomerID" in df.columns:
        col9.metric(
            "👥 Total Customer",
            f"{df['CustomerID'].nunique():,}"
        )

    st.divider()

    # QUICK INSIGHT
    top_country = df["Country"].value_counts().idxmax()

    st.markdown(f"""
    <div class="custom-box">
    <h3>📈 Quick Insight</h3>

    🌍 Negara dengan transaksi terbanyak:
    <b>{top_country}</b><br><br>

    📦 Total transaksi customer:
    <b>{len(df):,}</b><br><br>

    💰 Revenue keseluruhan:
    <b>${round(total_revenue,2):,}</b>

    </div>
    """, unsafe_allow_html=True)

    st.write("")

    # =========================
    # IDENTITAS PROJECT
    # =========================
    st.markdown("""
    <div class="custom-box">
    
    <h3>👩‍💻 Identitas Project</h3>

    <hr style="border:1px solid #dbeafe;">

    <b>📌 Nama:</b><br>
    DELVIA NABILA AURELIA ERWANT<br><br>

    <b>🎓 NIM:</b><br>
    24051214246<br><br>

    <b>🏫 Mata Kuliah:</b><br>
    Data Mining<br><br>

    <b>💻 Tools:</b><br>
    Python, Streamlit, Pandas, Matplotlib<br><br>

    <b>📂 Dataset:</b><br>
    E-Commerce Customer Transaction Dataset<br><br>

    <b>🎯 Tujuan Project:</b><br>
    Menganalisis pola transaksi customer dan visualisasi data
    untuk memahami perilaku pembelian customer e-commerce.

    </div>
    """, unsafe_allow_html=True)

    st.write("")

    # =========================
    # MINI ANALYTICS CARD
    # =========================
    st.subheader("📊 Mini Analytics")

    ana1, ana2, ana3 = st.columns(3)

    transaksi_tertinggi = round(df["Quantity"].max(), 2)
    rata_harga = round(df["UnitPrice"].mean(), 2)
    revenue_max = round((df["Quantity"] * df["UnitPrice"]).max(), 2)

    ana1.success(f"🔥 Quantity Tertinggi: {transaksi_tertinggi}")

    ana2.info(f"💰 Rata-rata Harga: ${rata_harga}")

    ana3.warning(f"🚀 Revenue Tertinggi: ${revenue_max}")

# =========================
# DATASET OVERVIEW
# =========================
elif menu == "📊 Dataset Overview":

    st.header("📊 Dataset Overview")

    row, col = df.shape

    c1, c2 = st.columns(2)

    c1.metric("Jumlah Baris", f"{row:,}")
    c2.metric("Jumlah Kolom", col)

    st.divider()

    jumlah_data = st.slider(
        "Pilih jumlah data",
        5,
        100,
        10
    )

    st.dataframe(
        df.head(jumlah_data),
        use_container_width=True
    )

    st.divider()

    st.subheader("📌 Missing Value")

    missing = df.isnull().sum()

    missing_df = pd.DataFrame({
        "Kolom": missing.index,
        "Missing Value": missing.values
    })

    st.dataframe(
        missing_df,
        use_container_width=True
    )

    st.divider()

    st.subheader("📈 Statistik Dataset")

    st.dataframe(
        df.describe(),
        use_container_width=True
    )

# =========================
# PREDICTION
# =========================
elif menu == "🤖 Prediction / Analysis":

    st.header("🤖 Prediction & Analysis")

    st.markdown("""
    <div class="custom-box">
    Simulasi analisis customer berdasarkan Quantity dan Unit Price.
    </div>
    """, unsafe_allow_html=True)

    col1, col2 = st.columns(2)

    with col1:
        quantity = st.number_input(
            "Masukkan Quantity",
            min_value=1,
            value=1
        )

    with col2:
        unitprice = st.number_input(
            "Masukkan Unit Price",
            min_value=1.0,
            value=1.0
        )

    if st.button("🔍 Proses Analisis"):

        total = quantity * unitprice

        st.success(
            f"💰 Total Pembelian Customer: {total}"
        )

        if total > 1000:
            kategori = "Customer Premium"
            st.info("Customer termasuk kategori pembelian besar")

        elif total > 500:
            kategori = "Customer Menengah"
            st.warning("Customer termasuk kategori pembelian menengah")

        else:
            kategori = "Customer Reguler"
            st.write("Customer termasuk kategori biasa")

        st.markdown(f"""
        <div class="custom-box">
        <h3>📌 Hasil Analisis</h3>

        Quantity: <b>{quantity}</b><br><br>

        Unit Price: <b>{unitprice}</b><br><br>

        Total Pembelian: <b>{total}</b><br><br>

        Kategori Customer:
        <b>{kategori}</b>

        </div>
        """, unsafe_allow_html=True)

# =========================
# VISUALIZATION
# =========================
elif menu == "📈 Visualization":

    st.header("📈 Visualization Dashboard")

    # HISTOGRAM QUANTITY
    st.subheader("📦 Distribusi Quantity")

    fig, ax = plt.subplots(figsize=(10,5))

    ax.hist(
        df["Quantity"],
        bins=30,
        color="#4f46e5",
        edgecolor="black"
    )

    ax.set_title("Histogram Quantity")
    ax.grid(alpha=0.3)

    st.pyplot(fig)

    st.divider()

    # HISTOGRAM UNIT PRICE
    st.subheader("💰 Distribusi Unit Price")

    fig2, ax2 = plt.subplots(figsize=(10,5))

    ax2.hist(
        df["UnitPrice"],
        bins=30,
        color="#0f766e",
        edgecolor="black"
    )

    ax2.set_title("Histogram Unit Price")
    ax2.grid(alpha=0.3)

    st.pyplot(fig2)

    st.divider()

    # PIE CHART
    if "Country" in df.columns:

        st.subheader("🌍 Persentase Negara")

        country = df["Country"].value_counts().head(5)

        fig3, ax3 = plt.subplots(figsize=(7,7))

        ax3.pie(
            country,
            labels=country.index,
            autopct='%1.1f%%'
        )

        st.pyplot(fig3)

        st.divider()

        st.subheader("📊 Quantity per Negara")

        country_data = (
            df.groupby("Country")["Quantity"]
            .sum()
            .sort_values(ascending=False)
            .head(10)
        )

        st.bar_chart(country_data)

    st.divider()

    # REVENUE CHART
    df["Revenue"] = df["Quantity"] * df["UnitPrice"]

    st.subheader("📈 Revenue Distribution")

    revenue_data = df["Revenue"].head(100)

    st.line_chart(revenue_data)

# =========================
# ABOUT
# =========================
elif menu == "ℹ️ About":

    st.header("ℹ️ About Project")

    st.markdown("""
    <div class="custom-box">

    <h3>📌 Metode</h3>

    - Data Mining<br>
    - Analisis Dataset<br>
    - Visualisasi Data<br>
    - Analisis Customer<br><br>

    <h3>🛠 Tools</h3>

    - Python<br>
    - Streamlit<br>
    - Pandas<br>
    - Matplotlib<br><br>

    <h3>🎯 Tujuan Project</h3>

    Membantu memahami pola transaksi customer
    melalui visualisasi dan analisis sederhana.

    </div>
    """, unsafe_allow_html=True)

    st.success(
        "✅ Project berhasil dibuat menggunakan Streamlit 🚀"
    )

# =========================
# FOOTER
# =========================
st.markdown("""
<div class="footer">
<hr>
E-Commerce Dashboard • Data Mining Project • Streamlit
</div>
""", unsafe_allow_html=True)

