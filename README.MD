# Sentiment Analysis Komentar Reddit menggunakan NLP

## Deskripsi Proyek
Proyek ini merupakan sistem **analisis sentimen data Reddit** menggunakan **Natural Language Processing (NLP)** berbasis **lexicon**. Program mengambil data dari Reddit melalui **Reddit API**, melakukan preprocessing teks berbahasa Indonesia, lalu mengklasifikasikan sentimen ke dalam kategori **positif**, **negatif**, atau **netral**.  

Selain klasifikasi sentimen, proyek ini juga menghasilkan **grafik distribusi sentimen** dan **WordCloud** untuk membantu melihat pola opini publik dari topik yang dianalisis.

---

## Fitur Utama
- Mengambil data post Reddit berdasarkan subreddit dan keyword tertentu
- Membersihkan dan menormalisasi teks
- Melakukan analisis sentimen berbasis lexicon
- Menyimpan hasil analisis ke file CSV
- Menampilkan grafik distribusi sentimen
- Menghasilkan WordCloud dari teks hasil preprocessing

---

## Tech Stack
- **Python**
- **PRAW (Reddit API)**
- **Pandas**
- **NLTK**
- **Matplotlib**
- **WordCloud**

---

## Struktur Folder
```bash
sentiment-analysis-reddit/
│
├── assets/
├── results/
│   ├── sentiment_result.csv
│   ├── sentiment_summary.csv
│   ├── sentiment_chart.png
│   └── wordcloud.png
│
├── sentiment_analysis.py
├── requirements.txt
├── README.md
└── .gitignore


Cara Menjalankan Proyek
1. Clone repository
git clone https://github.com/Gabrdvm/sentiment-analysis-reddit.git
cd sentiment-analysis-reddit
2. Buat virtual environment

Windows (PowerShell):

python -m venv .venv
.\.venv\Scripts\Activate.ps1

3. Install dependency
pip install -r requirements.txt

4. Jalankan program
python sentiment_analysis.py
Konfigurasi Reddit API

Cara Membuat Reddit API
Login ke Reddit lalu buka:
https://www.reddit.com/prefs/apps
Klik Create App / Create Another App
Isi form:
name: sentiment-analysis
app type: script
redirect uri: http://localhost:8080
Setelah dibuat, salin:
client_id
client_secret

Cara Memasukkan API ke Kode
Isi bagian ini di file sentiment_analysis.py:
CLIENT_ID = "YOUR_CLIENT_ID"
CLIENT_SECRET = "YOUR_CLIENT_SECRET"
USER_AGENT = "windows:sentiment-analysis-reddit:v1.0 (by /u/YOUR_REDDIT_USERNAME)"

Lalu gunakan pada PRAW:

import praw

reddit = praw.Reddit(
    client_id=CLIENT_ID,
    client_secret=CLIENT_SECRET,
    user_agent=USER_AGENT
)

Output Hasil
Setelah program dijalankan, hasil akan tersimpan pada folder results/, seperti:
sentiment_result.csv
sentiment_summary.csv
sentiment_chart.png
wordcloud.png