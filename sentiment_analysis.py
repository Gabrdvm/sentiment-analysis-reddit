import os
import re
import praw
import pandas as pd
import matplotlib.pyplot as plt
from wordcloud import WordCloud

# KONFIGURASI OUTPUT FOLDER
os.makedirs("results", exist_ok=True)
os.makedirs("assets", exist_ok=True)

# KONFIGURASI REDDIT API
CLIENT_ID = "YOUR_CLIENT_ID"
CLIENT_SECRET = "YOUR_CLIENT_SECRET"
USER_AGENT = "YOUR_USER_AGENT"

reddit = praw.Reddit(
    client_id=CLIENT_ID,
    client_secret=CLIENT_SECRET,
    user_agent=USER_AGENT
)

print("Koneksi Reddit API berhasil:", reddit.read_only)

# SUBREDDIT DAN KEYWORD PENCARIAN
subreddits = [
    "indonesia",
    "bali"
]

keywords = [
    "Timothy Anugrah",
    "Timothy Udayana",
    "Bullying Udayana",
    "Kasus Udayana",
    "perundungan Udayana",
    "mahasiswa Udayana",
    "Timothy bullying",
    "kasus mahasiswa Bali"
]

# NORMALISASI KATA TIDAK BAKU
normalization_dict = {
    "gak": "tidak",
    "ga": "tidak",
    "nggak": "tidak",
    "ngga": "tidak",
    "tdk": "tidak",
    "bgt": "banget",
    "krn": "karena",
    "karna": "karena",
    "udh": "sudah",
    "udah": "sudah",
    "trs": "terus",
    "tp": "tapi",
    "sm": "sama",
    "aja": "saja",
    "doang": "saja",
    "gue": "saya",
    "gw": "saya",
    "lu": "kamu",
    "loe": "kamu"
}

# STOPWORDS MANUAL BAHASA INDONESIA
stop_id = {
    "yang", "dan", "di", "ke", "dari", "untuk", "dengan", "atau", "pada",
    "adalah", "itu", "ini", "karena", "juga", "dalam", "sebagai", "agar",
    "oleh", "saat", "jadi", "sudah", "belum", "saya", "kamu", "dia", "mereka",
    "kami", "kita", "anda", "nya", "ada", "tidak", "iya", "ya", "kok",
    "dong", "deh", "lah", "pun", "aja", "saja", "buat", "biar", "nih",
    "kan", "si", "para", "bahwa", "bisa", "lebih", "masih", "semua",
    "banyak", "setelah", "sebelum", "tentang", "hingga", "tanpa", "dapat",
    "akan", "namun", "tetapi", "kalau", "jika", "supaya", "seperti",
    "aku", "kalian", "mau", "lagi", "nih", "itu", "ini", "karena", "tersebut"
}

# LEXICON SENTIMEN
positive_words = {
    "baik": 1,
    "bagus": 1,
    "mendukung": 1.5,
    "menguatkan": 1.5,
    "dukung": 1,
    "support": 1.5,
    "solidaritas": 1,
    "kepedulian": 1,
    "peduli": 1,
    "berpihak": 0.5,
    "empati": 1.5,
    "prihatin": 1,
    "kasihan": 1,
    "semangat": 1,
    "menghargai": 1,
    "mengapresiasi": 1,
    "bersama": 0.5,
    "adil": 1,
    "keadilan": 1.5,
    "menolong": 1,
    "bantu": 1,
    "berani": 0.5,
    "terharu": 1
}

negative_words = {
    "bully": -3,
    "perundungan": -3,
    "merundung": -3,
    "pelecehan": -3,
    "kekerasan": -3,
    "penganiayaan": -3,
    "aniaya": -3,
    "memukul": -2.5,
    "menyerang": -2,
    "memaksa": -1.5,
    "tekanan": -1.5,
    "tertekan": -2,
    "trauma": -2,
    "terluka": -2,
    "korban": -2,
    "sadis": -3,
    "kejam": -3,
    "jahat": -2,
    "parah": -1,
    "fatal": -2,
    "bunuh": -4,
    "mati": -3,
    "meninggal": -3,
    "memalukan": -1.5,
    "memprihatinkan": -1,
    "toxic": -1.5,
    "provokasi": -1,
    "skandal": -1.5,
    "kasus": -1,
    "pelaku": -2,
    "bersalah": -2,
    "melanggar": -1.5,
    "hukuman": -1,
    "ancaman": -2
}

lexicon = {}
lexicon.update(positive_words)
lexicon.update(negative_words)

# FUNGSI PREPROCESSING
def normalize_word(word):
    return normalization_dict.get(word, word)

def clean_text(text):
    if text is None:
        return ""

    text = text.lower()

    # hapus url
    text = re.sub(r"http\S+|www\S+", " ", text)

    # hapus newline
    text = text.replace("\n", " ")

    # sisakan huruf, angka, dan spasi
    text = re.sub(r"[^a-zA-Z0-9\s]", " ", text)

    # rapikan spasi
    text = re.sub(r"\s+", " ", text).strip()

    words = text.split()

    # normalisasi kata
    normalized_words = [normalize_word(word) for word in words]

    # hapus stopwords
    filtered_words = [word for word in normalized_words if word not in stop_id]

    return " ".join(filtered_words)

# FUNGSI SENTIMEN
def indo_sentiment(text):
    score = 0
    for word in text.split():
        if word in lexicon:
            score += lexicon[word]
    return score

def label_sentiment(score):
    if score > 0:
        return "positif"
    elif score < 0:
        return "negatif"
    else:
        return "netral"

# SCRAPING DATA REDDIT
posts = []

for kw in keywords:
    for sub in subreddits:
        try:
            subreddit = reddit.subreddit(sub)
            results = subreddit.search(kw, limit=100)

            for submission in results:
                combined_text = f"{submission.title} {submission.selftext}"

                posts.append({
                    "subreddit": sub,
                    "keyword": kw,
                    "title": submission.title,
                    "text": submission.selftext,
                    "combined_text": combined_text,
                    "score": submission.score,
                    "url": submission.url
                })

        except Exception as e:
            print(f"Error pada subreddit {sub} dengan keyword '{kw}': {e}")
            continue

df = pd.DataFrame(posts)

if df.empty:
    print("Tidak ada data yang berhasil diambil dari Reddit.")
    exit()

print("Jumlah data terkumpul:", len(df))

# HAPUS DUPLIKAT
df.drop_duplicates(subset=["title", "text", "url"], inplace=True)
df.reset_index(drop=True, inplace=True)

print("Jumlah data setelah hapus duplikat:", len(df))

# PREPROCESSING
df["clean_text"] = df["combined_text"].apply(clean_text)

# ANALISIS SENTIMEN
df["sentiment_score"] = df["clean_text"].apply(indo_sentiment)
df["sentiment_label"] = df["sentiment_score"].apply(label_sentiment)

# SIMPAN HASIL DATASET FINAL
df.to_csv("results/reddit_sentiment_results.csv", index=False, encoding="utf-8-sig")
print("Hasil analisis disimpan ke results/reddit_sentiment_results.csv")

# RINGKASAN SENTIMEN
sentiment_count = df["sentiment_label"].value_counts()
sentiment_percent = df["sentiment_label"].value_counts(normalize=True) * 100

summary_df = pd.DataFrame({
    "Jumlah": sentiment_count,
    "Persentase": sentiment_percent.round(2)
}).reset_index()

summary_df.columns = ["Sentimen", "Jumlah", "Persentase"]
summary_df.to_csv("results/sentiment_summary.csv", index=False, encoding="utf-8-sig")

print("\nRingkasan Sentimen:")
print(summary_df)

# VISUALISASI GRAFIK SENTIMEN
plt.figure(figsize=(8, 5))
bars = plt.bar(summary_df["Sentimen"], summary_df["Persentase"])

plt.title("Persentase Sentimen Komentar Reddit")
plt.xlabel("Kategori Sentimen")
plt.ylabel("Persentase (%)")
plt.ylim(0, 100)
plt.grid(axis="y", linestyle="--", alpha=0.5)

for bar in bars:
    value = bar.get_height()
    plt.text(
        bar.get_x() + bar.get_width() / 2,
        value + 1,
        f"{value:.2f}%",
        ha="center"
    )

plt.tight_layout()
plt.savefig("assets/sentiment_chart.png", dpi=300, bbox_inches="tight")
plt.show()

print("Grafik sentimen disimpan ke assets/sentiment_chart.png")

# =========================
# WORDCLOUD
# =========================
all_words = " ".join(df["clean_text"].dropna())

wc = WordCloud(
    width=1400,
    height=900,
    background_color="white",
    collocations=False
).generate(all_words)

plt.figure(figsize=(12, 8))
plt.imshow(wc, interpolation="bilinear")
plt.axis("off")
plt.title("WordCloud Hasil Analisis Sentimen")

# simpan hasil wordcloud
os.makedirs("results", exist_ok=True)
plt.savefig("results/wordcloud.png", dpi=300, bbox_inches="tight")

plt.show()
print("WordCloud berhasil disimpan di: results/wordcloud.png")

# PREVIEW HASIL
print("\nContoh hasil analisis:")
preview_cols = [
    "subreddit",
    "keyword",
    "title",
    "clean_text",
    "sentiment_score",
    "sentiment_label"
]
print(df[preview_cols].head(10).to_string(index=False))