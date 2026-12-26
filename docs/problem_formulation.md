# Problem Formulation

## 1.3 Rumusan Masalah

Berdasarkan latar belakang tersebut, proyek ini merumuskan tiga pertanyaan utama: 
1. Seberapa baik sentimen dapat diprediksi menggunakan pendekatan classical machine 
learning pada dataset berbahasa Indonesia? 
2. Apakah model kandidat memberikan manfaat nyata dibandingkan baseline, ataukah 
perbedaannya hanya berasal dari variasi antar-fold? 
3. Di mana model gagal dan apa penyebab kesalahan tersebut?

## 1.4 Tujuan Proyek

Proyek ini memiliki empat tujuan yang saling terkait: 
1. Membangun baseline yang bebas leakage sebagai titik pembanding yang sahih. 
2. Membandingkan berbagai fitur dan model secara adil dengan protokol validasi yang 
konsisten. 
3. Mendiagnosis kesalahan model untuk memahami keterbatasan pendekatan yang 
digunakan. 
4. Memilih satu model final yang dapat direproduksi berdasarkan kriteria pemilihan yang 
ditetapkan sebelum tuning dijalankan.

## 1.5 Ruang Lingkup

Proyek dibatasi pada dataset NusaX-Senti subset bahasa Indonesia, penggunaan algoritma 
classical machine learning (bukan deep learning), serta evaluasi pada metrik klasifikasi standar 
dengan macro-F1 sebagai metrik utama. 
