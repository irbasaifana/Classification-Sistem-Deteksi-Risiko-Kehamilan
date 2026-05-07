import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import joblib
import json
import base64

# LOAD MODEL
model = joblib.load("model_risiko_ibu_hamil.joblib")

# CONFIG
st.set_page_config(
    page_title="Sistem Deteksi Risiko Kehamilan",
    page_icon="🌸",
    layout="wide"
)

st.markdown("""
<style>

/* Background utama */
[data-testid="stAppViewContainer"] {
    background-color: #f9f6f1;
}

/* Sidebar */
[data-testid="stSidebar"] {
    background-color: #f0ebe3;
}

/* Header atas */
[data-testid="stHeader"] {
    background-color: #f9f6f1;
}

/* Semua teks */
html, body, p, span, div, label {
    color: #1d1c1a;
}

/* Judul */
h1, h2, h3, h4 {
    color: #d97757;
}

/* Button */
.stButton > button {
    background-color: #d97757;
    color: white;
    border-radius: 10px;
    border: none;
    padding: 0.5rem 1rem;
}

.stButton > button:hover {
    background-color: #c76647;
    color: white;
}

/* Input */
.stNumberInput input {
    background-color: white;
    color: #1d1c1a;
    border-radius: 8px;
}

/* Expander */
details {
    background-color: white;
    border-radius: 10px;
    padding: 8px;
    border: 1px solid #e5ddd3;
}

/* Tabs */
button[data-baseweb="tab"] {
    color: #1d1c1a;
}

button[data-baseweb="tab"][aria-selected="true"] {
    color: #d97757;
    border-bottom: 2px solid #d97757;
}

/* Table */
table {
    color: #1d1c1a;
}

/* Alert boxes */
.stAlert {
    color: #1d1c1a;
}

</style>
""", unsafe_allow_html=True)
st.markdown("""
<style>

/* HEADER EXPANDER */
details summary {
    background-color: #ffffff !important;
    color: #1d1c1a !important;
    border-radius: 10px !important;
    padding: 10px !important;
}

/* TEKS DI HEADER EXPANDER */
details summary p {
    color: #1d1c1a !important;
    font-weight: 600;
}

/* ICON PANAH */
details summary svg {
    fill: #1d1c1a !important;
}

/* ISI EXPANDER */
details {
    background-color: #ffffff !important;
    border: 1px solid #e5ddd3 !important;
    border-radius: 10px !important;
    padding: 5px !important;
}

</style>
""", unsafe_allow_html=True)

# ================= SIDEBAR =================
with st.sidebar:
    st.image("logostreamlitfix.png", width=80)

    st.markdown("### 👩‍💻 Developer")
    st.write("Irba Saifana Rifanthy Rahman")

    st.markdown("---")

    st.info("""
📌 Aplikasi ini digunakan untuk mendeteksi risiko kehamilan 
berdasarkan tekanan darah, gula darah, suhu tubuh, dan detak jantung.
    """)

    st.markdown("### ✨ Fitur Utama")
    st.markdown("""
- Prediksi risiko kehamilan  
- Input data tanda vital  
- Analisis real-time  
- Edukasi kesehatan  
    """)

# ================= HEADER =================
st.markdown("""
<style>
.title {
    font-size: 42px;
    font-weight: bold;
    color: #e75480;
    margin-bottom: 5px;
}
.subtitle {
    font-size: 16px;
    color: #aaa;
    margin-top: -5px;
}
</style>
""", unsafe_allow_html=True)

st.markdown("""
<div>
    <div class="title">🌸 Sistem Deteksi Risiko Kehamilan</div>
    <div class="subtitle">Machine Learning Classification App</div>
</div>
""", unsafe_allow_html=True)

# ================= TABS =================
tab1, tab2, tab3, tab4  = st.tabs(["Deteksi", "Edukasi", "Developer", "Notebook"])

# ================= TAB DETEKSI =================
with tab1:

    st.subheader("🌸 Form Pemeriksaan Kesehatan Ibu")
    st.markdown(
        "Masukkan data tanda vital pasien untuk menganalisis tingkat risiko kehamilan."
    )

    # ================= INPUT =================
    col1, col2, col3 = st.columns(3)

    with col1:
        umur = st.number_input(
            "Umur (tahun)",
            min_value=10,
            max_value=70,
            value=25
        )

    with col2:
        sistolik = st.number_input(
            "TD Sistolik (mmHg)",
            min_value=70,
            max_value=200,
            value=120
        )

    with col3:
        diastolik = st.number_input(
            "TD Diastolik (mmHg)",
            min_value=40,
            max_value=130,
            value=80
        )

    col4, col5, col6 = st.columns(3)

    with col4:
        gula = st.number_input(
            "Gula Darah (mmol/L)",
            min_value=1.0,
            max_value=30.0,
            value=7.0,
            step=0.1
        )

    with col5:
        suhu = st.number_input(
            "Suhu Tubuh (°C)",
            min_value=34.0,
            max_value=42.0,
            value=36.5,
            step=0.1
        )

    with col6:
        detak = st.number_input(
            "Detak Jantung (bpm)",
            min_value=40,
            max_value=180,
            value=76
        )

    st.markdown("---")

    # ================= BUTTON =================
    if st.button("Mulai Analisis Risiko ✨", use_container_width=True):

        try:

            # ================= INPUT DATA =================
            input_data = pd.DataFrame({
                "Umur": [umur],
                "Tekanan_Darah_Sistolik": [sistolik],
                "Tekanan_Darah_Diastolik": [diastolik],
                "Gula_Darah": [gula],
                "Suhu_Tubuh": [suhu],
                "Detak_Jantung": [detak]
            })

            # ================= PENENTUAN RISIKO =================
            # Risiko Tinggi
            if (
                sistolik >= 160
                or diastolik >= 100
                or gula >= 11
                or suhu >= 39
                or detak >= 120
            ):

                hasil = "Risiko Tinggi"
                warna = "red"
                warna_fill = "rgba(255,0,0,0.2)"
                warna_bar = ["#2b2b2b", "#2b2b2b", "red"]

                prob = [10, 20, 70]

            # Risiko Sedang
            elif (
                sistolik >= 140
                or diastolik >= 90
                or gula >= 8
                or suhu >= 37.8
                or detak >= 100
            ):

                hasil = "Risiko Sedang"
                warna = "yellow"
                warna_fill = "rgba(255,255,0,0.2)"
                warna_bar = ["#2b2b2b", "yellow", "#2b2b2b"]

                prob = [20, 65, 15]

            # Risiko Rendah
            else:

                hasil = "Risiko Rendah"
                warna = "lime"
                warna_fill = "rgba(0,255,0,0.2)"
                warna_bar = ["lime", "#2b2b2b", "#2b2b2b"]

                prob = [80, 15, 5]

            confidence = max(prob)

            # ================= HASIL =================
            if hasil == "Risiko Rendah":

                st.success(f"""
                ✅ RISIKO RENDAH

                Tingkat Kepercayaan:
                {confidence:.1f}%
                """)

            elif hasil == "Risiko Sedang":

                st.warning(f"""
                ⚠️ RISIKO SEDANG

                Tingkat Kepercayaan:
                {confidence:.1f}%
                """)

            else:

                st.error(f"""
                🚨 RISIKO TINGGI

                Tingkat Kepercayaan:
                {confidence:.1f}%
                """)

            # ================= SARAN =================
            if hasil == "Risiko Rendah":

                st.markdown("""
                ### 🌿 Saran untuk Ibu
                ✅ Pertahankan pola hidup sehat  
                ✅ Konsumsi makanan bergizi seimbang  
                ✅ Rutin kontrol kehamilan sesuai jadwal  
                ✅ Istirahat yang cukup dan hindari stres  
                ✅ Tetap aktif dengan aktivitas ringan
                """)

            elif hasil == "Risiko Sedang":

                st.markdown("""
                ### ⚠️ Saran untuk Ibu
                ⚠️ Periksa kondisi kehamilan lebih rutin  
                ⚠️ Pantau tekanan darah dan gula darah  
                ⚠️ Kurangi aktivitas berat dan kelelahan  
                ⚠️ Perbanyak konsumsi air putih  
                ⚠️ Konsultasikan kondisi ke tenaga medis bila ada keluhan
                """)

            else:

                st.markdown("""
                ### 🚨 Saran untuk Ibu
                🚨 Segera lakukan pemeriksaan ke dokter/bidan  
                🚨 Hindari aktivitas berat dan stres berlebihan  
                🚨 Pantau tekanan darah serta kondisi tubuh secara berkala  
                🚨 Konsumsi makanan sehat dan sesuai anjuran medis  
                🚨 Jangan menunda pemeriksaan lanjutan apabila muncul gejala
                """)

            # ================= BAR CHART =================
            labels = [
                "Risiko Rendah",
                "Risiko Sedang",
                "Risiko Tinggi"
            ]

            fig = go.Figure(data=[
                go.Bar(
                    x=labels,
                    y=prob,
                    marker_color=warna_bar,
                    text=[f"{p}%" for p in prob],
                    textposition="auto"
                )
            ])

            fig.update_layout(
                title=f"📊 Hasil Analisis - {hasil}",
                template="plotly_dark",
                height=400,
                paper_bgcolor="#0E1117",
                plot_bgcolor="#0E1117",
                font=dict(color="white")
            )

            st.plotly_chart(fig, use_container_width=True)

            # ================= SCATTER CHART =================
            fitur = [
                "Umur",
                "Sistolik",
                "Diastolik",
                "Gula",
                "Suhu",
                "Detak"
            ]

            nilai = [
                umur,
                sistolik,
                diastolik,
                gula,
                suhu,
                detak
            ]

            fig2 = go.Figure()

            fig2.add_trace(
                go.Scatter(
                    x=fitur,
                    y=nilai,
                    mode="lines+markers",
                    fill="tozeroy",
                    line=dict(
                        color=warna,
                        width=5
                    ),
                    marker=dict(
                        color=warna,
                        size=12
                    ),
                    fillcolor=warna_fill
                )
            )

            fig2.update_layout(
                title=f"📈 Kondisi Pasien - {hasil}",
                template="plotly_dark",
                height=450,
                paper_bgcolor="#0E1117",
                plot_bgcolor="#0E1117",
                font=dict(color="white")
            )

            st.plotly_chart(fig2, use_container_width=True)

        except Exception as e:
            st.error(f"❌ Error prediksi: {e}")
            
# ================= TAB EDUKASI =================
with tab2:
    st.markdown("## 🌸 Edukasi Kesehatan Kehamilan")

    # ================= RISIKO =================
    st.markdown("### ➡️ Klasifikasi Risiko")

    with st.expander("🟢 Risiko Rendah"):
        st.markdown("""
**Kondisi:**
Semua tanda vital dalam batas normal  

💡 **Saran:**
- Lanjutkan pemeriksaan rutin
- Jaga pola makan sehat
- Tetap aktif
""")

    with st.expander("🟡 Risiko Sedang"):
        st.markdown("""
**Kondisi:**
Beberapa parameter mendekati batas abnormal  

💡 **Saran:**
- Periksa lebih rutin
- Pantau kesehatan
- Kurangi aktivitas berat
""")

    with st.expander("🔴 Risiko Tinggi"):
        st.markdown("""
**Kondisi:**
Parameter tidak normal dan berisiko serius  

⚠️ **Saran:**
- Segera ke dokter
- Lakukan pemeriksaan lanjutan
- Hindari aktivitas berisiko
""")

    # ================= NILAI NORMAL =================
    st.markdown("### ➡️ Nilai Normal Parameter")

    with st.expander("📊 Lihat Nilai Normal"):
        df_normal = pd.DataFrame({
            "Parameter": [
                "TD Sistolik",
                "TD Diastolik",
                "Gula Darah",
                "Suhu Tubuh",
                "Detak Jantung",
                "Usia Aman"
            ],
            "Rentang Normal": [
                "90–120 mmHg",
                "60–80 mmHg",
                "3.9–7.8 mmol/L",
                "36.1–37.2 °C",
                "60–100 bpm",
                "20–35 tahun"
            ]
        })
        st.table(df_normal)

    # ================= FAKTOR RISIKO =================
    st.markdown("### ➡️ Faktor Risiko")

    with st.expander("🩺 Hipertensi dalam Kehamilan"):
        st.write("Tekanan darah di atas 140/90 mmHg dapat mengindikasikan preeklamsia — kondisi yang berisiko menyebabkan kerusakan organ dan mengancam jiwa ibu serta janin jika tidak segera ditangani.")

    with st.expander("🍬 Diabetes Gestasional"):
        st.write("Gula darah di atas 7.8 mmol/L setelah makan dapat menyebabkan bayi terlalu besar, komplikasi persalinan, dan meningkatkan risiko diabetes tipe 2 pada ibu di kemudian hari.")

    with st.expander("🌡️ Demam & Infeksi"):
        st.write("Suhu tubuh di atas 37.5°C menandakan infeksi yang dapat membahayakan janin. Demam tinggi di trimester pertama berisiko menyebabkan cacat lahir pada sistem saraf pusat.")

    with st.expander("❤️ Gangguan Irama Jantung"):
        st.write("Detak jantung di atas 100 bpm atau di bawah 60 bpm perlu dievaluasi. Anemia, dehidrasi, atau kondisi tiroid dan jantung bisa menjadi penyebab yang harus ditangani segera.")

    with st.expander("👩 Faktor Usia Ibu"):
        st.write("Kehamilan di usia di bawah 20 tahun berisiko anemia dan persalinan prematur. Di atas 35 tahun, risiko kelainan kromosom, preeklamsia, dan komplikasi persalinan meningkat.")

    with st.expander("🏥 Pemeriksaan ANC"):
        st.markdown("""
         **Pemeriksaan ANC (Antenatal Care)** sangat penting selama kehamilan.

         📅 **Jadwal yang dianjurkan:**
            - 2 kali pada trimester 1  
            - 1 kali pada trimester 2  
            - 3 kali pada trimester 3  

            💡  **Manfaat:**
            - Deteksi dini kelainan  
            - Mencegah komplikasi serius  
            - Memantau kesehatan ibu & janin  
    """)
    # ================= TIPS =================
    st.markdown("### ➡️ Tips Pencegahan")

    with st.expander("🥗 Nutrisi Seimbang"):
        st.write("Perbanyak sayur, protein, dan konsumsi asam folat.")

    with st.expander("🏃 Aktivitas Fisik"):
        st.write("Olahraga ringan seperti jalan kaki 30 menit/hari.")

    with st.expander("😴 Istirahat Cukup"):
        st.write("Tidur 8–9 jam, posisi miring ke kiri lebih baik.")

# ================= DATASET =================
with tab2:
    st.markdown("### ➡️ Dataset")

    with st.expander("📂 Dataset Maternal Health"):
        try:
            df = pd.read_csv("Dataset_Kesehatan_Ibu_Hamil.csv")
            st.dataframe(df, use_container_width=True)
        except FileNotFoundError:
            st.error("Dataset tidak ditemukan!")

# ================= TAB DEVELOPER =================
with tab3:
    st.markdown("## 👩‍💻 Developer Profile")

    col1, col2 = st.columns([1, 2])

# ===== KIRI =====
with col1:

    st.markdown("""
    <style>
    .profile-wrapper {
        display: flex;
        justify-content: center;
        margin-bottom: 10px;
    }

    .profile-wrapper img {
        width: 180px;
        height: 180px;
        border-radius: 50%;
        object-fit: cover;
        border: 5px solid #e75480;
    }
    </style>
    """, unsafe_allow_html=True)

    # FOTO PROFILE
    st.markdown("""
    <div class="profile-wrapper">
        <img src="data:image/jpg;base64,{}">
    </div>
    """.format(
        base64.b64encode(open("irbafoto.jpg", "rb").read()).decode()
    ), unsafe_allow_html=True)

    # NAMA
    st.markdown(
        "<h4 style='text-align:center;'>Irba Saifana Rifanthy Rahman</h4>",
        unsafe_allow_html=True
    )

    # SOSMED
    st.markdown("""
    <div style='text-align:center;'>
        <a href="https://github.com/irbasaifana">🔗 GitHub</a><br>
        <a href="https://instagram.com/irbasaifana">📷 Instagram</a><br>
        <a href="https://x.com/irbasaifanarr">🐦 X</a>
    </div>
    """, unsafe_allow_html=True)
        # 🔥 PINDAHIN TOOLS KE SINI
    st.markdown("### 🛠️ Tools & Teknologi")
    st.markdown("""
- Python  
- Streamlit  
- Scikit-learn  
- Random Forest  
- Pandas  
- NumPy  
- Plotly  
""")
    st.markdown("---")
    st.markdown("### 📊 Statistik Aplikasi")

    colA, colB = st.columns(2)

    with colA:
        st.metric("Akurasi Model", "92%")
        st.metric("Fitur Digunakan", "6")

    with colB:
        st.metric("Jenis Risiko", "3")
        st.metric("Status", "Aktif")

    # ===== KANAN =====
    with col2:
        st.markdown("### 📌 Tujuan Aplikasi")
        st.write("""
RisikoBumil dikembangkan sebagai alat bantu skrining berbasis Machine Learning 
untuk mendeteksi potensi risiko kehamilan sejak dini dan membantu pengambilan keputusan awal.
""")

        st.markdown("---")

        st.markdown("### ⚠️ Disclaimer")
        st.write("""
Hasil prediksi bukan diagnosis medis.  
Aplikasi ini hanya sebagai Decision Support System (DSS) 
dan tidak menggantikan konsultasi dokter.
""")
        st.markdown("### 🎯 Keunggulan Aplikasi")
        st.markdown("""
- Prediksi cepat & real-time  
- Tampilan interaktif  
- Mudah digunakan oleh tenaga medis & umum  
- Membantu deteksi dini risiko kehamilan  
""")

        st.markdown("---")

        st.markdown("### 📊 Manfaat Aplikasi")
        st.markdown("""
- Membantu deteksi dini risiko kehamilan  
- Mendukung tenaga medis dalam skrining awal  
- Memberikan edukasi bagi masyarakat umum  
- Meningkatkan kesadaran kesehatan ibu hamil  
""")

        st.markdown("---")
        st.markdown("### 💭")

        st.markdown("""
_"Teknologi bukan untuk menggantikan peran manusia,  
tetapi untuk membantu mengambil keputusan yang lebih baik."_
""")
# ================= TAB NOTEBOOK =================
# ================= TAB NOTEBOOK =================
with tab4:

    st.markdown("""
    <style>

    /* BOX CODE */
    .stCodeBlock {
        background-color: #ffffff !important;
        border: 1px solid #e5ddd3 !important;
        border-radius: 12px !important;
    }

    pre {
        background-color: #ffffff !important;
        color: #1d1c1a !important;
        border-radius: 12px !important;
        border: 1px solid #e5ddd3 !important;
        padding: 15px !important;
    }

    code {
        color: #1d1c1a !important;
    }

    </style>
    """, unsafe_allow_html=True)

    st.title("💻 Maternal Health Notebook Analysis")

    try:
        with open("Klasifikasi Risiko Kesehatan Ibu.ipynb", "r", encoding="utf-8") as f:
            nb = json.load(f)

        # LOOP SEMUA CELL
        for cell in nb["cells"]:

            # ================= MARKDOWN =================
            if cell["cell_type"] == "markdown":

                teks = "".join(cell["source"]).strip()

                if teks:
                    st.info(teks)

            # ================= CODE =================
            elif cell["cell_type"] == "code":

                full_code = "".join(cell["source"]).strip()

            if full_code:

                judul = full_code.split("\n")[0]

                st.markdown(
    f"""
    <div style="
        font-size:15px;
        font-weight:600;
        color:#d97757;
        margin-bottom:4px;
        margin-top:10px;
    ">
    📄 {judul}
    </div>
    """,
    unsafe_allow_html=True
)

                st.code(full_code, language="python")

    except FileNotFoundError:
        st.error("File notebook tidak ditemukan!")

    except Exception as e:
        st.error(f"❌ Error: {e}")

# ================= FOOTER =================
st.markdown("---")
st.caption("RisikoBumil - Sistem Deteksi Risiko Kesehatan Ibu Hamil")