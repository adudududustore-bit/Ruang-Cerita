"""Streamlit membungkus website HTML + CSS (index.html) agar bisa dipublikasikan di Streamlit Cloud."""
import base64
import io
import re
from pathlib import Path

import streamlit as st
import streamlit.components.v1 as components
from PIL import Image

BASE = Path(__file__).parent

st.set_page_config(page_title="Ruang Cerita Yudi Saputra | My Digital CV",
                   page_icon="📝", layout="wide", initial_sidebar_state="collapsed")

# Sembunyikan header/footer Streamlit dan hapus jarak agar website tampil penuh
st.markdown("""
<style>
#MainMenu, header, footer {visibility: hidden;}
.block-container {padding: 0 !important; max-width: 100% !important;}
</style>
""", unsafe_allow_html=True)


def b64(path: str) -> str:
    return base64.b64encode((BASE / path).read_bytes()).decode()


@st.cache_data
def img_uri(rel: str, stamp: int) -> str:
    """Perkecil gambar (maks 1400 px) lalu ubah jadi data URI agar halaman tetap ringan.
    `stamp` (waktu ubah file) membuat cache otomatis diperbarui saat gambar diganti."""
    im = Image.open(BASE / rel).convert("RGB")
    im.thumbnail((1400, 1400))
    buf = io.BytesIO()
    im.save(buf, "JPEG", quality=82, optimize=True)
    return "data:image/jpeg;base64," + base64.b64encode(buf.getvalue()).decode()


def embed(match):
    try:
        rel = match.group(1)
        return f'src="{img_uri(rel, (BASE / rel).stat().st_mtime_ns)}"'
    except FileNotFoundError:
        return match.group(0)


html = (BASE / "index.html").read_text(encoding="utf-8")
css = (BASE / "css" / "style.css").read_text(encoding="utf-8")

# Streamlit menampilkan HTML di dalam iframe, jadi CSS, foto, dan CV harus "ditanam" langsung
html = html.replace('<link rel="stylesheet" href="css/style.css">', f"<style>{css}</style>")
# Semua gambar di folder assets (foto dan sertifikat) ditanam otomatis
html = re.sub(r'src="(assets/[^"]+\.(?:jpg|jpeg|png|webp))"', embed, html)
html = html.replace('href="assets/cv.pdf" download',
                    'href="data:application/pdf;base64,' + b64("assets/cv.pdf") + '" download="CV-Yudi-Saputra.pdf"')

# Tautan #anchor di dalam iframe harus tetap di halaman itu sendiri (bukan membuka ulang aplikasi)
html = html.replace("<head>", '<head>\n  <base href="about:srcdoc">', 1)

# Streamlit versi baru memakai st.iframe, versi lama memakai components.html
if hasattr(st, "iframe"):
    st.iframe(html, height=1000)
else:
    components.html(html, height=1000, scrolling=True)

# Tombol cadangan untuk unduh CV (di luar iframe, pasti berfungsi)
_, tengah, _ = st.columns([1, 2, 1])
with tengah:
    st.download_button("Unduh CV (PDF)", data=(BASE / "assets" / "cv.pdf").read_bytes(),
                       file_name="CV-Yudi-Saputra.pdf", mime="application/pdf")