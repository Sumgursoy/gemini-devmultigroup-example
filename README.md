# 📚 Attention is All You Need - RAG Uygulaması

Bu uygulama, ünlü "Attention is All You Need" makalesini kullanarak akıllı soru-cevap sistemi sunan bir **RAG (Retrieval-Augmented Generation)** uygulamasıdır. Google Gemini API ve LangChain kullanılarak geliştirilmiştir.

## 🚀 Özellikler

- **Akıllı Soru-Cevap**: Google Gemini API ile güçlendirilmiş doğal dil işleme
- **Verimli Arama**: ChromaDB ile hızlı ve doğru doküman arama
- **Kaynak Referansları**: Her cevap için kaynak doküman bilgileri
- **Çok Dilli Destek**: Türkçe ve İngilizce sorular desteklenir
- **Modern Arayüz**: Streamlit ile responsive ve kullanıcı dostu tasarım
- **Transformer Odaklı**: "Attention is All You Need" makalesine özel

## 📋 Gereksinimler

- Python 3.8+
- Google API Key (Gemini API erişimi için)
- İnternet bağlantısı

## 🛠️ Kurulum

1. **Repository'yi klonlayın:**
```bash
git clone https://github.com/kullanıcıadınız/gemini-devmultigroup-example.git
cd gemini-devmultigroup-example
```

2. **Sanal ortam oluşturun (önerilen):**
```bash
python -m venv venv
# Windows
venv\Scripts\activate
# Linux/Mac
source venv/bin/activate
```

3. **Gerekli paketleri yükleyin:**
```bash
pip install -r Requirement.txt
```

4. **Environment dosyasını ayarlayın:**
```bash
# env.example dosyasını .env olarak kopyalayın
cp env.example .env
# .env dosyasını düzenleyerek Google API key'inizi ekleyin
```

5. **Google API Key'i edinme:**
   - [Google Cloud Console](https://console.cloud.google.com/) adresine gidin
   - Yeni bir proje oluşturun veya mevcut projeyi seçin
   - "APIs & Services" > "Credentials" bölümüne gidin
   - "Create Credentials" > "API Key" seçin
   - Oluşturulan API key'i `.env` dosyasına ekleyin

## 🎯 Çalıştırma

```bash
streamlit run app.py
```

Uygulama varsayılan olarak `http://localhost:8501` adresinde çalışacaktır.

## 💡 Kullanım

1. **Başlangıç**: Uygulama açıldıktan sonra RAG sistemi otomatik olarak yüklenecektir
2. **Soru Sorma**: Soru kutusuna istediğiniz soruyu yazın
3. **Cevap Alma**: "Soru Sor" butonuna tıklayın
4. **Kaynak İnceleme**: Cevap altındaki "Kaynak Dokümanlar" bölümünden referansları görüntüleyin

## 🔍 Örnek Sorular

- What is encoder?
- How does attention mechanism work?
- What is the difference between encoder and decoder?
- Transformer mimarisinin avantajları nelerdir?
- Multi-head attention nedir?
- Position encoding nasıl çalışır?
- Self-attention nasıl hesaplanır?
- What are the key innovations of the Transformer model?

## 📁 Proje Yapısı

```
gemini-devmultigroup-example/
├── app.py                    # Ana Streamlit uygulaması
├── attentionisallyouneed.pdf # Kaynak PDF dokümanı
├── gemini_juypter_notebook.ipynb # Jupyter notebook örneği
├── README.md                 # Proje dokumentasyonu
├── Requirement.txt          # Python bağımlılıkları
├── env.example              # Environment değişkenleri şablonu
└── .gitignore              # Git ignore dosyası
```

## 🔧 Teknik Detaylar

- **Backend**: LangChain + Google Gemini API
- **Vector Database**: ChromaDB
- **Frontend**: Streamlit
- **PDF İşleme**: PyPDFLoader
- **Embeddings**: Google Generative AI Embeddings

## 🤝 Katkıda Bulunma

1. Fork yapın
2. Feature branch oluşturun (`git checkout -b feature/amazing-feature`)
3. Değişikliklerinizi commit edin (`git commit -m 'Add amazing feature'`)
4. Branch'inizi push edin (`git push origin feature/amazing-feature`)
5. Pull Request oluşturun

## 📄 Lisans

Bu proje MIT lisansı altında lisanslanmıştır.

## 📞 İletişim

Sorularınız için issue açabilir veya doğrudan iletişime geçebilirsiniz.

---

**Not**: Bu uygulama eğitim amaçlı geliştirilmiştir ve "Attention is All You Need" makalesinin içeriğini anlamak için tasarlanmıştır.

