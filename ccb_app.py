import streamlit as st
from ccb_agent import analyze_change_request, load_governance_rules

st.set_page_config(
    page_title="ERP & AI Governance CCB Agent",
    page_icon="⚖️",
    layout="wide"
)

# Üst Başlık ve Profil Konumlandırma
st.title("⚖️ ERP Değişiklik Yönetimi & AI Risk Analizi Ajanı")
st.markdown("**PMP | ISO/IEC 27001 | ISO/IEC 42001** Uyumlu Otonom Değişiklik Kontrol Kurulu (CCB) Asistanı")
st.divider()

# Sol Menü (Sidebar) - Ayarlar ve Kurumsal Anayasa
with st.sidebar:
    st.header("⚙️ Sistem & API Ayarları")
    api_key = st.text_input(
        "Google Gemini API Key (Opsiyonel)",
        type="password",
        help="Boş bırakırsanız sistem yerleşik Kurumsal Kural Motoru (Simülasyon Modu) ile çalışır."
    )
    st.info("💡 **İpucu:** API anahtarı girmeden de örnek senaryoları test edebilirsiniz.")
    
    st.divider()
    with st.expander("📜 Aktif Kurumsal Politikalar (RAG Kaynağı)"):
        st.text(load_governance_rules())

# Ana Ekran İki Sütunlu Yapı
col1, col2 = st.columns([1, 1.3], gap="large")

with col1:
    st.subheader("📝 Yeni Değişiklik Talebi (Change Request)")
    
    # Hızlı Test İçin Hazır Senaryo Seçici
    sample_scenarios = {
        "Özel Talep Yazacağım...": "",
        "Senaryo 1 (Yüksek Riskli AI & Dış API)": "Satın alma modülüne tedarikçi tekliflerini otomatik puanlayıp siparişi insan onayı olmadan onaylayan bir yapay zeka modülü ekleyelim ve tedarikçi finansal verilerini dış bulut API'sine gönderelim.",
        "Senaryo 2 (Orta Riskli Süreç Değişikliği)": "Üretim planlama ekranına vardiya bazlı fire oranı hesaplama alanı ekleyelim ve haftalık özetleri departman müdürlerine otomatik e-posta atalım.",
        "Senaryo 3 (Düşük Riskli Raporlama)": "Stok kartları ekranında malzeme koduna göre arama filtresini hızlandıralım."
    }
    
    selected_sample = st.selectbox("Hızlı Test Senaryosu Seçin:", list(sample_scenarios.keys()))
    
    default_text = sample_scenarios[selected_sample]
    request_input = st.text_area(
        "ERP / AI Değişiklik Talebi Detayı:",
        value=default_text,
        height=180,
        placeholder="Örn: Finans modülüne fatura anormalliklerini tespit eden bir AI asistanı entegre etmek istiyoruz..."
    )
    
    analyze_btn = st.button("🔍 CCB Etki & Risk Analizini Başlat", type="primary", use_container_width=True)

with col2:
    st.subheader("📋 Çoklu Uzmanlık Denetim Raporu")
    
    if analyze_btn:
        if not request_input.strip():
            st.warning("Lütfen analiz edilecek bir değişiklik talebi girin veya soldan hazır bir senaryo seçin.")
        else:
            with st.spinner("PMP, ISO 27001 ve ISO 42001 ajanları talebi değerlendiriyor..."):
                report = analyze_change_request(request_input, api_key)
                st.markdown(report)
                
                st.divider()
                st.download_button(
                    label="📥 Denetim Raporunu İndir (.md)",
                    data=report,
                    file_name="CCB_Risk_Analiz_Raporu.md",
                    mime="text/markdown"
                )
    else:
        st.info("👈 Sol taraftan bir değişiklik talebi girip **'CCB Etki & Risk Analizini Başlat'** butonuna tıklayın.")
