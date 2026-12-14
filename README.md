⚖️ ERP Change Control & AI Governance Multi-Agent System

Kurumsal ERP sistemlerine gelen yeni geliştirme ve yapay zeka entegrasyonu taleplerini (Change Request); PMP (Proje Yönetimi), ISO/IEC 27001 (Bilgi Güvenliği) ve ISO/IEC 42001 (Yapay Zeka Yönetim Sistemi) standartları çerçevesinde analiz eden otonom Değişiklik Kontrol Kurulu (CCB) karar destek prototipidir.

🎯 Projenin Amacı ve Çözülen Problem

11 yılı aşkın ERP yöneticiliği ve Endüstri Mühendisliği tecrübesiyle tasarlanan bu sistem, kurumların yeni teknoloji taleplerini canlı ortama almadan önce karşılaştığı 3 temel riski tek ekranda denetler:
1. PMP & Süreç Riski: Kapsam kayması (Scope Creep), tahmini adam/gün eforu ve test (UAT) gereksinimleri.
2. ISO 27001 Bilgi Güvenliği: Dış API veri çıkışı, şifreleme, rol bazlı erişim kontrolü (RBAC) ve denetim izi (Audit Trail).
3. ISO 42001 AI Yönetişimi: Algoritmik şeffaflık (Explainable AI), insan gözetimi (Human-in-the-Loop) ve veri yanlılığı riskleri.

⚙️ Mimari ve Çalışma Prensibi

• RAG (Retrieval-Augmented Generation) Mantığı: Ajan, değerlendirme yaparken kurumun iç politika dokümanı olan governance_rules.txt dosyasını referans alır.
• Hibrit Çalışma Modu: Google Gemini API anahtarı ile canlı LLM analizi yapabildiği gibi, API anahtarı girilmediğinde yerleşik Kurumsal Kural Motoru (Simülasyon Modu) ile kesintisiz risk skorlaması sunar.
• Denetim Çıktısı: Üretilen çoklu uzmanlık raporu tek tıkla .md formatında indirilebilir.

🚀 Kurulum ve Çalıştırma

bash
# Gerekli kütüphaneleri yükleyin
pip install -r requirements.txt

# Uygulamayı başlatın
streamlit run ccb_app.py
Kodu dikkatli kullanın.

🛠️ Kullanılan Teknolojiler

• Geliştirme Ortamı: VS Code & GitHub Copilot
• Programlama Dili & Arayüz: Python, Streamlit
• AI Altyapısı: Google GenAI SDK (gemini-2.5-flash) & Rule-Based Engine