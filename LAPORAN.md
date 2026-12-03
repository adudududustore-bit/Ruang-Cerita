# LAPORAN UJIAN AKHIR SEMESTER
**Mata Kuliah:** Aplikasi Berbasis Web | **Prodi:** Teknologi Informasi, Universitas Teuku Umar
**Dosen:** Ilham Juliwardi, S.Pd., M.Pd.T
**Nama / NIM:** Yudi Saputra / (isi NIM)  |  **Link website:** (isi link Netlify)  |  **Repository:** (isi link GitHub)

## 1. Pendahuluan
"My Digital CV" saya buat dalam bentuk **blog pribadi bernama Ruang Cerita**. Selain berisi tulisan, blog ini memuat 7 bagian wajib (Home, About Me, Education, Skills, Experience & Achievement, Portfolio, Contact Me), dengan sertifikat ditampilkan di bagian Portfolio. Dengan begitu pengunjung mengenal saya lewat cerita, bukan sekadar daftar data. Website dibuat hanya dengan **HTML (struktur)** dan **CSS (tampilan dan interaksi)**.

## 2. Struktur Folder
```
my-digital-cv/
├── index.html      ← struktur halaman
├── css/style.css   ← tampilan dan interaksi
└── assets/         ← foto.jpg, cv.pdf
```

## 3. Struktur HTML
| Elemen | Fungsi |
|---|---|
| `<head>` | Judul, meta viewport (responsif), font, tautan CSS |
| `<header>` + `<nav>` | Navbar, tautan `<a href="#id">` ke 7 bagian |
| `<main>` | 7 `<section>` dengan `id` masing-masing |
| `<article>` | Satu tulisan blog / satu pengalaman |
| `<aside>` | Kartu penulis di Home |
| `<figure>` + `<figcaption>` | Satu sertifikat beserta keterangannya |
| `<details>` + `<summary>` | Accordion pendidikan |
| `<blockquote>`, `<dl>` | Kutipan dan data diri |
| `<form>` | Formulir kontak |
| `<input type="checkbox/radio">` | Saklar tersembunyi yang dibaca CSS |

## 4. Fitur Interaktif (13 fitur, murni HTML + CSS)
| No | Fitur | Cara kerja |
|---|---|---|
| 1 | Mode gelap/terang | Checkbox `#theme`; `#theme:checked ~ .site` mengganti variabel warna. |
| 2 | Menu hamburger (HP) | Checkbox `#burger`; `#burger:checked ~ .site .menu{display:flex}`. |
| 3 | Progress bar membaca | `animation-timeline: scroll(root)` menggerakkan `scaleX` sesuai posisi scroll. |
| 4 | Filter tulisan blog | Radio button; `#f-web:checked ~ .posts .post:not(.web){display:none}`. |
| 5 | Baca tulisan (popup) | Tautan `href="#post1"`; `.modal:target{display:grid}`. |
| 6 | Tombol suka | Checkbox di dalam label; `:checked` mengganti ikon ♡ menjadi ♥ dengan animasi `pop`. |
| 7 | Accordion pendidikan | Tag HTML `<details>`; CSS mengubah ikon + / − dan menganimasikan isi. |
| 8 | Lingkaran skill | `conic-gradient` + `@property --p` dianimasikan dengan `@keyframes`. |
| 9 | Tab Experience/Achievement | Radio button + `:checked`. |
| 10 | Portfolio gaya CV | Proyek ditulis seperti CV (judul, tahun di kanan, poin-poin, label teknologi) memakai `<article>`, `<ul>`, dan Flexbox. |
| 11 | Validasi formulir | `required`, `type="email"`, `minlength`; CSS `:valid` / `:invalid`. |
| 12 | Ticker berjalan dan efek hover | `@keyframes run` menggeser teks; `transition` pada tombol dan kartu. |
| 13 | Perbesar sertifikat | Tiap sertifikat adalah `<figure>` ber-`id`; tautan `href="#c1"` mengaktifkan `.cert:target` sehingga gambar tampil satu layar penuh, ditutup dengan ✕ atau klik di luar gambar. |

## 5. Penjelasan CSS
- **CSS variable** menyimpan warna sehingga mode gelap cukup mengganti nilainya.
- **Grid** untuk tata letak Home, About, dan daftar tulisan; **Flexbox** untuk navbar dan slider.
- **Dua font:** Space Grotesk untuk antarmuka, Source Serif 4 untuk teks bacaan agar nyaman dibaca seperti blog.
- **Media query** `max-width:860px` untuk HP; `prefers-reduced-motion` mematikan animasi bagi yang memintanya.

## 6. Publikasi
GitHub: buat repository, unggah semua isi folder (`index.html` di root). Netlify: *Add new site → Import from GitHub*, build command kosong, *Deploy*.

## 7. Screenshot
(Tempel screenshot tiap bagian, tampilan HP, mode gelap, dan popup tulisan.)

## 8. Kesimpulan
Website memenuhi 7 bagian wajib dan lebih dari 5 fitur interaktif tanpa JavaScript, sehingga struktur dan fungsinya mudah dijelaskan.
