# Attention is All You Need - RAG Uygulaması

Bu uygulama, "Attention is All You Need" makalesini kullanarak soru-cevap sistemi sunan bir RAG (Retrieval-Augmented Generation) uygulamasıdır.

## Kurulum

1. Gerekli paketleri yükleyin:
```bash
pip install -r Requirement.txt
```

2. `.env` dosyası oluşturun ve Google API key'inizi ekleyin:
```
GOOGLE_API_KEY=your_google_api_key_here
```

3. PDF dosyasının doğru konumda olduğundan emin olun:
   - `attentionisallyouneed.pdf` dosyası aynı klasörde olmalıdır

## Çalıştırma

```bash
streamlit run app.py
```

## Kullanım

1. Uygulama açıldıktan sonra RAG sistemi otomatik olarak yüklenecektir
2. Soru kutusuna istediğiniz soruyu yazın
3. "Soru Sor" butonuna tıklayın
4. Cevap ve kaynak dokümanları görüntüleyin

## Örnek Sorular

- What is encoder?
- How does attention mechanism work?
- What is the difference between encoder and decoder?
- Transformer mimarisinin avantajları nelerdir?
- Multi-head attention nedir?
- Position encoding nasıl çalışır?

## Özellikler

- Google Gemini API ile güçlendirilmiş cevaplar
- ChromaDB ile verimli doküman arama
- Kaynak doküman görüntüleme
- Türkçe ve İngilizce sorular desteklenir
- Responsive Streamlit arayüzü

