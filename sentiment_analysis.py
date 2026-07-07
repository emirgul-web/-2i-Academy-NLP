import pandas as pd
import string
from textblob import TextBlob

# --- 1. ADIM: VERİYİ YÜKLEME ---
df = pd.read_csv('IMDB Dataset.csv') 

# Stop words listesi (duraklama kelimeleri)
STOP_WORDS = set(["the", "a", "an", "and", "or", "but", "in", "on", "at", "to", "for", "with", "is", "was", "it", "of", "this", "that"])

# --- 2. ADIM: METİN TEMİZLEME FONKSİYONU ---
def clean_text(text):
    if not isinstance(text, str):
        return ""
    
    # Küçük harfe çevirme
    text = text.lower()
    
    # Noktalama işaretlerini kaldırma
    text = text.translate(str.maketrans('', '', string.punctuation))
    
    # Tokenizasyon ve Stop Words filtreleme
    words = text.split()
    cleaned_words = [word for word in words if word not in STOP_WORDS]
    
    return " ".join(cleaned_words)

# Temizleme fonksiyonunu uygulama 
df['cleaned_review'] = df['review'].apply(clean_text)


# --- 3. ADIM: DUYGU ANALİZİ (SENTIMENT ANALYSIS) FONKSİYONU ---
def get_sentiment_label(text):
    score = TextBlob(text).sentiment.polarity
    
    if score > 0.1:
        return "Positive"
    elif score < -0.1:
        return "Negative"
    else:
        return "Neutral"

# Etiketleme fonksiyonunu temizlenmiş metne uygulama
df['sentiment'] = df['cleaned_review'].apply(get_sentiment_label)


# --- 4. ADIM: İSTATİSTİKLERİ YAZDIRMA ---
sentiment_counts = df['sentiment'].value_counts()

print("--- Duygu Analizi Sonuç İstatistikleri ---")
print(sentiment_counts)
print("-" * 42)
print(f"Toplam İncelenen Yorum Sayısı: {len(df)}")

print("\nVeri Setinden Örnekler:")
# İlk 5 satırın orijinal metnini ve yapay zekanın verdiği duygu etiketini ekrana basar
print(df[['review', 'sentiment']].head())