# Dataset Description

## 2.1 Sumber dan Struktur Dataset

Dataset yang digunakan adalah NusaX-Senti subset bahasa Indonesia (Winata dkk., 
2023), yang diturunkan dari SmSA dengan lisensi CC BY-SA 4.0. Dataset terdiri atas tiga 
bagian: train (500 teks), valid (100 teks), dan test (400 teks). Hanya bahasa Indonesia yang 
dipakai agar kalimat paralel antarbahasa tidak bocor antara data latih dan data uji. 
Untuk keperluan eksplorasi dan validasi, digunakan dev set sebanyak 600 teks yang merupakan 
gabungan dari train dan valid. Dev set ini memiliki distribusi kelas: negative 230 teks, neutral 
143 teks, dan positive 227 teks, tanpa missing value dan tanpa duplikat. 

## Tabel 2. Distribusi Kelas pada Dev Set

| Kelas | Jumlah | Proporsi |
|---|---|---|
| negative | 230 | 38,3% |
| neutral | 143 | 23,8% |
| positive | 227 | 37,8% |
| Total | 600 | 100% |

## 2.2 Analisis Distribusi Kelas

Gambar 1 menampilkan distribusi kelas dan panjang teks pada dev set. Dari distribusi 
tersebut terlihat bahwa neutral adalah kelas minoritas (23,8%) dan teksnya paling pendek. 
Sebaliknya, teks positive cenderung paling panjang. Ketidakseimbangan kelas ini menjadi salah 
satu tantangan utama dalam proyek, karena model cenderung bias ke kelas mayoritas jika tidak 
ditangani dengan tepat. 

![Distribusi kelas dan panjang teks](../results/figures/fig_distribusi_kelas.png)

Gambar 1. Distribusi kelas dan panjang teks pada dev set
