import streamlit as st
import pandas as pd
import plotly.express as px

# --- 1. Konfigurasi Halaman ---
st.set_page_config(page_title="Dashboard Transportasi", layout="wide")

st.title("🚆 Dashboard Statistik Transportasi Umum")
st.write("Visualisasi data penumpang harian di 10 hub transportasi besar di Indonesia.")

# --- 2. Data Dummy: Transportasi (10 Data) ---
data = {
    'Nama_Lokasi': [
        'Bandara Soekarno-Hatta', 'Stasiun Gambir', 'Pelabuhan Merak', 
        'Bandara Ngurah Rai', 'Stasiun Gubeng', 'Pelabuhan Ketapang',
        'Bandara Kualanamu', 'Stasiun Tugu', 'Pelabuhan Bakauheni', 'Terminal Tirtonadi'
    ],
    'Kota': [
        'Tangerang', 'Jakarta', 'Cilegon', 
        'Denpasar', 'Surabaya', 'Banyuwangi',
        'Medan', 'Yogyakarta', 'Lampung', 'Solo'
    ],
    'Jenis': [
        'Udara', 'Kereta Api', 'Laut', 
        'Udara', 'Kereta Api', 'Laut',
        'Udara', 'Kereta Api', 'Laut', 'Bus'
    ],
    'Penumpang_Harian': [120000, 45000, 35000, 60000, 30000, 25000, 40000, 28000, 32000, 15000],
    'Kapasitas_Max': [150000, 50000, 40000, 70000, 35000, 30000, 50000, 30000, 38000, 20000],
    # Koordinat Lokasi Asli
    'Latitude': [-6.1256, -6.1767, -5.9336, -8.7467, -7.2654, -8.1466, 3.6422, -7.7892, -5.8715, -7.5505],
    'Longitude': [106.6558, 106.8306, 105.9928, 115.1668, 112.7519, 114.3961, 98.8776, 110.3635, 105.7533, 110.8174]
}

df = pd.DataFrame(data)

# --- 3. Dropdown Menu (Sidebar) ---
st.sidebar.header("Pengaturan Visualisasi")
jenis_chart = st.sidebar.selectbox(
    "Pilih Tipe Visualisasi:",
    ("Bar Chart", "Pie Chart", "Line Chart", "Area Chart", "Map (Peta)")
)

# Filter Data (Opsional - Tambahan fitur kecil)
filter_jenis = st.sidebar.multiselect(
    "Filter Jenis Transportasi:",
    options=df['Jenis'].unique(),
    default=df['Jenis'].unique()
)
df_filtered = df[df['Jenis'].isin(filter_jenis)]

# --- 4. Logika Visualisasi ---
st.subheader(f"Analisis: {jenis_chart}")

if df_filtered.empty:
    st.warning("Tidak ada data yang dipilih. Silakan centang filter di sebelah kiri.")
else:
    if jenis_chart == "Bar Chart":
        # Bar Chart: Membandingkan jumlah penumpang antar lokasi
        fig = px.bar(df_filtered, x='Nama_Lokasi', y='Penumpang_Harian', 
                     color='Jenis', # Warna beda tiap jenis transport
                     title="Jumlah Penumpang Harian per Lokasi",
                     text_auto='.2s')
        st.plotly_chart(fig, use_container_width=True)

    elif jenis_chart == "Pie Chart":
        # Pie Chart: Kontribusi penumpang berdasarkan Jenis Transportasi
        # Kita group dulu by Jenis agar Pie Chart lebih bermakna
        df_group = df_filtered.groupby('Jenis')['Penumpang_Harian'].sum().reset_index()
        fig = px.pie(df_group, values='Penumpang_Harian', names='Jenis', 
                     title="Proporsi Penumpang berdasarkan Moda Transportasi",
                     hole=0.4) # Donut chart style
        st.plotly_chart(fig, use_container_width=True)

    elif jenis_chart == "Line Chart":
        # Line Chart: Melihat fluktuasi/perbandingan data
        fig = px.line(df_filtered, x='Nama_Lokasi', y='Penumpang_Harian', markers=True,
                      title="Grafik Penumpang Lintas Lokasi")
        st.plotly_chart(fig, use_container_width=True)

    elif jenis_chart == "Area Chart":
        # Area Chart: Visualisasi volume
        fig = px.area(df_filtered, x='Nama_Lokasi', y='Penumpang_Harian', 
                      color='Jenis',
                      title="Volume Penumpang (Area View)")
        st.plotly_chart(fig, use_container_width=True)

    elif jenis_chart == "Map (Peta)":
        st.write("Peta Persebaran Hub Transportasi:")
        
        # Map: Lokasi Hub Transportasi
        fig = px.scatter_mapbox(
            df_filtered, 
            lat="Latitude", 
            lon="Longitude", 
            hover_name="Nama_Lokasi", 
            hover_data=["Kota", "Penumpang_Harian", "Jenis"],
            color="Jenis",              # Warna titik berdasarkan jenis (Udara/Laut/Darat)
            size="Penumpang_Harian",    # Besar titik berdasarkan jumlah penumpang
            size_max=25, 
            zoom=4, 
            mapbox_style="open-street-map"
        )
        fig.update_layout(margin={"r":0,"t":0,"l":0,"b":0})
        st.plotly_chart(fig, use_container_width=True)

# --- 5. Menampilkan Data Tabel ---
with st.expander("Lihat Detail Data Transportasi"):
    st.dataframe(df_filtered)