# i2i Academy - NLP Sentiment Analysis Ödevi 🚀

Bu repoyu, i2i Systems yaz stajı programı (i2i Academy) kapsamında hazırladığım ilk Doğal Dil İşleme (NLP) ödevim için oluşturdum.

## Projede Ne Yaptım?

Veri tabanlarındaki düzenli sayıların aksine, darmadağınık insan dilini yapay zekaya algılatmaya çalıştım. Kaggle'dan IMDB film yorumları veri setini çektim ve metinleri bizzat okumama gerek kalmadan algoritmaya analiz ettirdim. 

Adım adım şunları uyguladım:
* **Metin Temizleme:** Noktalama işaretlerini sildim, tüm metni küçük harfe çevirdim ve analize katkısı olmayan bağlaçları (Stop Words) temizledim.
* **Duygu Analizi (Sentiment Analysis):** Temizlenen metinleri `TextBlob` kütüphanesiyle analiz ettim. Algoritma her cümlenin matematiksel duygu skorunu (polarity) hesaplayıp yorumları "Positive", "Negative" veya "Neutral" olarak etiketledi.
* **Sonuç:** Yapay zekanın tamamen sıfırdan ürettiği tahminleri ve genel istatistikleri terminale yazdırdım.

## Kullanılan Teknolojiler

* Python
* Pandas
* TextBlob

## Nasıl Çalıştırılır?

1. Bu repoyu bilgisayarınıza klonlayın.
2. Kaggle üzerinden "IMDB Dataset of 50K Movie Reviews" veri setini indirin ve proje klasörünün içine `reviews.csv` adıyla bırakın.
3. Terminali açıp `pip install pandas textblob` komutuyla gerekli kütüphaneleri kurun.
4. Terminalden kodun bulunduğu klasöre giderek `python main.py` komutunu çalıştırın.
