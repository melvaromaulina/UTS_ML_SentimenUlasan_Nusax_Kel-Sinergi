# Project Overview

Proyek ini merupakan proyek Machine Learning Klasik End-to-End dengan Project ID 
A14. Judul proyek adalah “Analisis Sentimen Ulasan Berbahasa Indonesia Menggunakan 
Classical Machine Learning”. Proyek dikerjakan oleh Kelompok Sinergi pada kelas IF-A Pagi, 
Jurusan Teknik Informatika, Universitas Mikroskil, Tahun Ajaran 2026/2027. 

| Komponen | Keterangan |
|---|---|
| Project ID | A14 |
| Judul | Analisis Sentimen Ulasan Berbahasa Indonesia Menggunakan Classical Machine Learning |
| Kelas | IF-A Pagi |
| Kelompok | Sinergi |
| Dataset | https://github.com/IndoNLP/nusax/tree/main/datasets/sentiment |
| Repositori | https://github.com/melvaromaulina/UTS_ML_SentimenUlasan_Nusax_Kel-Sinergi |

## Latar Belakang

Perkembangan platform digital di Indonesia telah mengubah cara pengguna 
menyampaikan opini. Ulasan daring—baik pada aplikasi belanja, layanan transportasi, restoran, 
hingga media sosial—menghasilkan volume teks yang sangat besar setiap harinya. Bagi 
pengguna, ulasan membantu mengambil keputusan; bagi pengelola layanan, ulasan menjadi 
sumber umpan balik yang berharga. Namun, volume ulasan yang terlalu banyak membuat proses 
membaca satu per satu menjadi tidak praktis dan tidak efisien. 

Kondisi ini menciptakan kebutuhan akan sistem yang mampu meringkas opini pengguna 
secara otomatis. Analisis sentimen merupakan pendekatan yang tepat untuk menjawab kebutuhan 
tersebut, yaitu dengan memprediksi sentimen dari teks ulasan ke dalam kelas-kelas yang 
bermakna. Pada proyek ini, sentimen diprediksi ke dalam tiga kelas: negative, neutral, dan 
positive. 

Bahasa Indonesia memiliki tantangan tersendiri dalam analisis sentimen. Teks ulasan 
berbahasa Indonesia sering kali bersifat informal, mengandung singkatan, slang, typo, serta 
campuran bahasa. Selain itu, kata negasi seperti “tidak”, “enggak”, dan “bukan” dapat membalik 
makna sentimen, sehingga penanganannya tidak boleh diabaikan. Tantangan lain adalah 
ketidakseimbangan kelas dan ketergantungan topik, di mana model berisiko mempelajari ciri 
topik tertentu alih-alih sentimen yang sebenarnya. 

Di sisi lain, pendekatan classical machine learning—seperti Logistic Regression, Linear 
SVM, dan Naive Bayes—masih relevan untuk analisis sentimen, terutama pada dataset 
berukuran kecil hingga menengah. Pendekatan ini memiliki kelebihan berupa sederhana, cepat 
dilatih, mudah ditafsirkan, dan dapat direproduksi. Meskipun deep learning menawarkan 
performa tinggi, classical machine learning tetap menjadi baseline yang kuat dan sering kali cukup untuk kebutuhan praktis, terutama ketika sumber daya komputasi dan data terbatas. 

Berdasarkan pertimbangan tersebut, proyek ini memilih pendekatan classical machine 
learning untuk menganalisis sentimen ulasan berbahasa Indonesia pada dataset NusaX-Senti 
subset bahasa Indonesia. Proyek tidak berhenti pada pencapaian skor tertinggi, tetapi juga 
menekankan baseline yang bebas leakage, perbandingan fitur dan model secara adil, diagnosis 
kesalahan, serta pemilihan model final yang dapat direproduksi. 
