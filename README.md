# Analisis Sentimen Ulasan Berbahasa Indonesia (NusaX-Senti) - UTS Milestone 1

Proyek kelompok mata kuliah Machine Learning. Topik: text mining, klasifikasi sentimen tiga kelas (negative, neutral, positive) pada teks ulasan berbahasa Indonesia, memakai classical machine learning.

- Kelompok: Sinergi
- Anggota: Melva Romaulina Br Sitorus (231110028)
            Hotnida Junita PAsaribu (221111292)
            Karin Kenisa Br Sitepu (231111550)
- Project ID: A14

## Isi repository

| Berkas | Keterangan |
|---|---|
| `UTS_ML_Milestone1_NusaX_Sentiment_v2.ipynb` | Notebook eksperimen lengkap (EDA, preprocessing, fitur, baseline, kandidat, validasi, error analysis awal) |
| `Laporan_UTS_Milestone1_NusaX_Sentiment.pdf` | Laporan Milestone 1 |
| `requirements.txt` | Versi library, dibuat otomatis oleh notebook pada sel terakhir |
| `experiment_log.csv` | Log semua run eksperimen (model, fitur, seed, metrik) |
| `error_analysis_sample_kategori.csv` | 50 sampel error beserta kategori penyebab (draft yang diperiksa kelompok) |

Berkas `requirements.txt`, `experiment_log.csv`, dan `error_analysis_sample_kategori.csv` dihasilkan saat notebook dijalankan; unggah hasil dari run kelompok.

## Dataset

- Nama: NusaX-Senti, subset bahasa Indonesia (train 500, valid 100, test 400)
- Sumber: https://github.com/IndoNLP/nusax/tree/main/datasets/sentiment (folder `indonesian`)
- Referensi: Winata dkk. (2023), NusaX: Multilingual Parallel Sentiment Dataset for 10 Indonesian Local Languages, EACL 2023. https://arxiv.org/abs/2205.15960
- Lisensi: CC BY-SA 4.0 ([ISI: konfirmasi pada repository sumber])
- Data tidak disalin ke repository ini. Notebook mengunduh langsung dari URL mentah GitHub sehingga tidak perlu unggah data manual.

## Cara menjalankan ulang

1. Buka notebook di Google Colab (Upload, atau buka dari GitHub).
2. Pilih menu Runtime, lalu Restart and run all.
3. Tunggu seluruh sel selesai (data kecil, hanya beberapa menit).
4. Untuk menjalankan lokal: `pip install -r requirements.txt`, lalu jalankan notebook dengan Jupyter. Butuh koneksi internet untuk mengunduh dataset.

Seed acak ditetapkan `SEED = 42` pada seluruh pembagian data dan model, sehingga hasil dapat diulang pada versi library yang sama.

## Desain evaluasi singkat

- Train dan valid digabung menjadi dev set 600 teks; dipakai untuk memilih fitur dan model dengan Stratified 5-Fold.
- Test set 400 teks tidak dipakai saat memilih model; dipakai satu kali untuk baseline dan model terpilih.
- TF-IDF dipelajari di dalam scikit-learn Pipeline sehingga tidak terjadi data leakage.
- Metrik utama: macro-F1. Metrik pendukung: accuracy, macro-precision, macro-recall, confusion matrix.

## Ringkasan hasil awal

Angka berikut berasal dari run notebook dengan seed 42 (macro-F1 rata-rata ± simpangan baku, Stratified 5-Fold pada dev 600).

| Model | Fitur | Macro-F1 CV |
|---|---|---|
| Logistic Regression (baseline) | word_1gram | 0.7459 ± 0.0384 |
| Logistic Regression | char_2-5gram | 0.7741 ± 0.0337 |
| Linear SVM | char_2-5gram | 0.7679 ± 0.0399 |
| Random Forest | word_1gram | 0.7522 ± 0.0333 |

Pada test set: baseline macro-F1 0.7353, Logistic Regression + char_2-5gram 0.7424. Selisih antar model masih lebih kecil daripada variasi antar-fold, sehingga belum ada model final. Tabel lengkap ada di laporan (Tabel 14 dan Tabel 25).

## Keterbatasan

Dataset kecil; kelas neutral paling sulit dikenali; preprocessing belum menangani slang dan negasi; tuning dan model final menjadi bagian tahap selanjutnya.

## Penggunaan AI

AI digunakan sebagai alat bantu menyusun kerangka notebook, laporan, dan draft kategori error. Kelompok bertanggung jawab atas kebenaran data, kode, hasil, dan isi laporan.

## Milestone 2 (UAS, Pertemuan 9)

| Berkas | Keterangan |
|---|---|
| `Laporan_Milestone2_Kelompok-Sinergi.pdf` | Laporan Milestone 2 |
| `UAS_ML_Milestone2_NusaX_Sentiment.ipynb` | Implementasi model tambahan dan eksperimen komparatif |
| `m2_perbandingan.csv` | Tabel perbandingan 14 konfigurasi |
| `m2_stabilitas.csv`, `m2_skor_per_fold.csv`, `m2_per_kelas.csv` | Kestabilan, skor per fold, metrik per kelas |
| `m2_konfigurasi.json` | Konfigurasi eksperimen |
| `fig_f1.png`, `fig_cm.png` | Visualisasi evaluasi |

Cara menjalankan: buka notebook Milestone 2 di Google Colab, pilih Runtime, lalu Restart and run all (butuh internet untuk mengunduh data). Versi library ada di `requirements.txt`.

Rencana Pertemuan 10-14: analisis fitur (M3), representasi teks lanjutan (M4), diagnosis (M5), tuning dan model final (M6), finalisasi dan presentasi (M7).

## Milestone 3 (UAS, Pertemuan 10)

| Berkas | Keterangan |
|---|---|
| `Laporan_Milestone3_Kelompok-Sinergi.pdf` | Laporan Milestone 3 |
| `UAS_ML_Milestone3_Feature_Analysis.ipynb` | Analisis fitur, feature engineering, dan feature selection |
| `m3_*.csv`, `m3_konfigurasi.json` | Tabel hasil dan konfigurasi |
| `fig_m3_analisis.png`, `fig_m3_hasil.png` | Visualisasi |

Cara menjalankan: buka notebook di Google Colab lalu jalankan semua sel.

## Milestone 4 (UAS, Pertemuan 11)

| Berkas | Keterangan |
|---|---|
| `Laporan_Milestone4_Kelompok-Sinergi.pdf` | Laporan Milestone 4 |
| `UAS_ML_Milestone4_Representasi_Teks.ipynb` | Preprocessing, BoW/TF-IDF, n-gram, negasi, OOV, perbandingan model |
| `m4_*.csv`, `m4_konfigurasi.json`, `fig_m4_cm.png` | Bukti hasil eksperimen dan konfigurasi |

Cara menjalankan: buka notebook di Google Colab lalu jalankan semua sel.

## Milestone 5 (UAS, Pertemuan 12)

| Berkas | Keterangan |
|---|---|
| `Laporan_Milestone5_Kelompok-Sinergi.pdf` | Laporan Milestone 5 |
| `UAS_ML_Milestone5_Diagnostik.ipynb` | Error, segmen, threshold, kurva, learning curve, robustness |
| `m5_*.csv`, `m5_konfigurasi.json`, `fig_m5_*.png` | Bukti hasil dan konfigurasi |

Cara menjalankan: buka notebook di Google Colab lalu jalankan semua sel.

## Milestone 6, 7, dan Presentasi Akhir (UAS, Pertemuan 13-14)

| Berkas | Keterangan |
|---|---|
| `Laporan_Milestone6_Kelompok-Sinergi.pdf`, `UAS_ML_Milestone6_Tuning.ipynb` | Tuning dan pemilihan model |
| `Laporan_Milestone7_Kelompok-Sinergi.pdf`, `UAS_ML_Milestone7_Final.ipynb` | Evaluasi akhir, interpretasi, robustness |
| `Final_Presentation_Report_Kelompok-Sinergi.pdf`, `Presentasi_Kelompok-Sinergi.pptx` | Laporan presentasi dan slide |
| `REPRODUCIBILITY.md`, `requirements.txt` | Lingkungan dan cara menjalankan ulang |
| `m6_*`, `m7_*`, `fig_m6_*`, `fig_m7_*` | Hasil dan konfigurasi |

**Model final:** TF-IDF n-gram karakter 2-5 + fitur panjang teks, Linear SVM (C=0.3, class_weight balanced). Test set: macro-F1 0.788, accuracy 0.795.
