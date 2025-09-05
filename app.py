import streamlit as st
import os
import nest_asyncio
from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_chroma import Chroma
from langchain_google_genai import GoogleGenerativeAIEmbeddings, ChatGoogleGenerativeAI
from langchain.chains import create_retrieval_chain
from langchain_core.prompts import ChatPromptTemplate
from langchain.chains.combine_documents import create_stuff_documents_chain
from dotenv import load_dotenv

# AsyncIO event loop hatasını önlemek için
nest_asyncio.apply()

# Sayfa konfigürasyonu
st.set_page_config(
    page_title="Attention is All You Need - RAG",
    page_icon="📚",
    layout="wide"
)

# .env dosyasından API key'i yükle
load_dotenv()

# Başlık
st.title("📚 Attention is All You Need - RAG Uygulaması")
st.markdown("Bu uygulama, 'Attention is All You Need' makalesini kullanarak sorularınızı yanıtlar.")

# Sidebar - Uygulama Bilgileri
with st.sidebar:
    st.header("Uygulama Bilgileri")
    st.info("Bu RAG uygulaması Google Gemini API ve ChromaDB kullanarak çalışır.")
    st.markdown("**Kullanılan Makale:** Attention is All You Need (Transformer)")

@st.cache_resource
def initialize_rag_chain():
    """RAG zincirini başlat ve cache'le"""
    try:
        # PDF dosyasını yükle
        loader = PyPDFLoader("attentionisallyouneed.pdf")
        data = loader.load()
        
        # Metni parçalara böl
        text_splitter = RecursiveCharacterTextSplitter(chunk_size=1000)
        docs = text_splitter.split_documents(data)
        
        # Embeddings oluştur
        embeddings = GoogleGenerativeAIEmbeddings(model="models/embedding-001")
        
        # Vector store oluştur
        vectorstore = Chroma.from_documents(documents=docs, embedding=embeddings)
        
        # Retriever oluştur
        retriever = vectorstore.as_retriever(search_type="similarity", search_kwargs={"k": 10})
        
        # LLM oluştur
        llm = ChatGoogleGenerativeAI(
            model="gemini-1.5-flash",
            temperature=0.3,
            max_tokens=500
        )
        
        # Sistem promptu
        system_prompt = (
            "Sen soru cevaplama görevleri için bir asistansın. "
            "Verilen bağlam bilgilerini kullanarak soruları yanıtla. "
            "Eğer cevabı bilmiyorsan, bilmediğini söyle. "
            "Maksimum üç cümle kullan ve cevabı doğru tut."
            "\n\n"
            "{context}"
        )
        
        # Prompt template oluştur
        prompt = ChatPromptTemplate.from_messages([
            ("system", system_prompt),
            ("human", "{input}")
        ])
        
        # Soru-cevap zinciri oluştur
        question_answer_chain = create_stuff_documents_chain(llm, prompt)
        
        # RAG zinciri oluştur
        rag_chain = create_retrieval_chain(retriever, question_answer_chain)
        
        return rag_chain, len(docs)
        
    except Exception as e:
        if "There is no current event loop in thread" in str(e):
            st.error("RAG zinciri başlatılırken hata oluştu: AsyncIO event loop bulunamadı. Lütfen 'nest_asyncio' paketinin kurulu olduğundan ve 'nest_asyncio.apply()' fonksiyonunun çağrıldığından emin olun.")
        else:
            st.error(f"RAG zinciri başlatılırken hata oluştu: {str(e)}")
        return None, 0

# RAG zincirini başlat
if 'rag_chain' not in st.session_state:
    with st.spinner("RAG sistemi yükleniyor..."):
        rag_chain, doc_count = initialize_rag_chain()
        if rag_chain:
            st.session_state.rag_chain = rag_chain
            st.session_state.doc_count = doc_count
            st.success(f"RAG sistemi başarıyla yüklendi! {doc_count} belge parçası işlendi.")
        else:
            st.error("RAG sistemi yüklenemedi. Lütfen API key'inizin doğru olduğundan ve gerekli paketlerin kurulu olduğundan emin olun.")
            st.stop()

# Ana uygulama arayüzü
if st.session_state.get('rag_chain'):
    # Soru girişi
    user_question = st.text_input(
        "Sorunuzu yazın:",
        placeholder="Örnek: What is encoder? / Transformer nedir? / Attention mechanism nasıl çalışır?"
    )
    
    # Soru gönder butonu
    if st.button("Soru Sor", type="primary") or user_question:
        if user_question.strip():
            with st.spinner("Cevap hazırlanıyor..."):
                try:
                    # RAG zincirini çalıştır
                    response = st.session_state.rag_chain.invoke({"input": user_question})
                    
                    # Cevabı göster
                    st.subheader("Cevap:")
                    st.write(response["answer"])
                    
                    # Kaynak bilgilerini göster
                    with st.expander("Kaynak Dokümanlar"):
                        for i, doc in enumerate(response["context"]):
                            st.write(f"**Kaynak {i+1}:**")
                            st.write(doc.page_content[:300] + "...")
                            st.write(f"**Sayfa:** {doc.metadata.get('page', 'Bilinmiyor')}")
                            st.divider()
                            
                except Exception as e:
                    st.error(f"Soru yanıtlanırken hata oluştu: {str(e)}")
        else:
            st.warning("Lütfen bir soru yazın.")

# Alt bilgi
st.markdown("---")
st.markdown(
    """
    **Not:** Bu uygulama Google Gemini API kullanır. 
    API key'inizi .env dosyasında GOOGLE_API_KEY olarak tanımlamanız gerekir.
    """
)

# Örnek sorular
with st.expander("Örnek Sorular"):
    st.markdown("""
    - What is encoder?
    - How does attention mechanism work?
    - What is the difference between encoder and decoder?
    - Transformer mimarisinin avantajları nelerdir?
    - Multi-head attention nedir?
    - Position encoding nasıl çalışır?
    """)
