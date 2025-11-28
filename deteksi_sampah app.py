import streamlit as st
import pandas as pd

# --- DATA SAMPAH ---
data = {
    "Nama Sampah": ["Plastik", "Kertas", "Botol", "Daun", "Logam", "Sisa Makanan", "Kaca"],
    "Jenis": ["Anorganik", "Organik", "Anorganik", "Organik", "Anorganik", "Organik", "Anorganik"],
     "Penjelasan": [
        "Sampah plastik sulit terurai, sebaiknya didaur ulang menjadi bahan kerajinan.",
        "Kertas mudah terurai dan bisa digunakan kembali atau dibuat kompos.",
        "Botol bekas bisa digunakan ulang atau dijual ke pengepul.",
        "Daun termasuk sampah organik, bisa dijadikan pupuk kompos.",
        "Logam dapat didaur ulang dan dilebur untuk produk baru.",
        "Sisa makanan dapat diolah menjadi kompos.",
        "Kaca bisa didaur ulang untuk membuat botol atau barang baru."
    ]
}
df = pd.DataFrame(data)

# --- DESAIN UTAMA ---
st.set_page_config(page_title="Deteksi Jenis Sampah", page_icon="♻️", layout="centered")

st.title("♻️ Aplikasi Pendeteksi Jenis Sampah (Organik & Anorganik)")
st.write("Aplikasi ini membantu mengenali jenis sampah dan memberikan saran pengelolaannya.")

# --- INPUT SAMPAH ---
st.subheader("Pilih Jenis Sampah:")
pilihan = st.selectbox("Pilih salah satu:", df["Nama Sampah"])

# --- HASIL DETEKSI ---
hasil = df[df["Nama Sampah"] == pilihan].iloc[0]

st.success(f"### 🗑️ Jenis Sampah: {hasil['Jenis']}")
st.info(f"*Penjelasan:* {hasil['Penjelasan']}")

# --- BONUS: Gambar Contoh (opsional) ---
gambar_path = {
    "Plastik": "gambar/plastik.jpg",
    "Kertas": "gambar/kertas.jpg",
    "Botol": "gambar/botol.jpg",
    "Daun": "gambar/daun.jpg",
    "Logam": "gambar/logam.jpg",
    "Sisa Makanan": "gambar/sisa.jpg",
    "Kaca": "gambar/kaca.jpg"
}

if pilihan in gambar_path:
    try:
        st.image(gambar_path[pilihan], caption=f"Contoh sampah {pilihan.lower()}")
    except:
        st.warning("Gambar contoh belum tersedia di folder 'gambar'.")

# --- EDUKASI TAMBAHAN ---
with st.expander("📚 Tips Pengelolaan Sampah"):
    st.write("""
    - Pisahkan sampah organik dan anorganik sejak dari rumah.
    - Gunakan kembali barang yang masih bisa dipakai.
    - Kurangi penggunaan plastik sekali pakai.
    - Daur ulang atau jual barang bekas ke bank sampah.
    """)
