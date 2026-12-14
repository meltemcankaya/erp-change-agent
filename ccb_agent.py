import os
from google import genai

def load_governance_rules(file_path="governance_rules.txt"):
    """Kurumsal kurallar dokümanını okur (RAG temel mantığı)."""
    if os.path.exists(file_path):
        with open(file_path, "r", encoding="utf-8") as file:
            return file.read()
    return "Kurumsal kural dosyası bulunamadı."

def analyze_change_request(request_text, api_key=None):
    """
    ERP/AI değişiklik talebini 3 farklı yönetişim perspektifinden analiz eder:
    1. PMP & Süreç Mimarı
    2. ISO 27001 Bilgi Güvenliği Denetçisi
    3. ISO 42001 AI Yönetişim Denetçisi
    """
    rules = load_governance_rules()

    # Gerçek API Anahtarı varsa Gemini ile canlı analiz yapar
    if api_key and api_key.strip():
        try:
            client = genai.Client(api_key=api_key.strip())
            prompt = f"""
            Sen kıdemli bir ERP Yöneticisi, PMP, ISO 27001 Baş Denetçisi ve ISO 42001 Baş Denetçisisin.
            Aşağıdaki kurumsal politikaları referans alarak, gelen ERP/AI değişiklik talebini analiz et.

            KURUMSAL POLİTİKALAR:
            {rules}

            GELEN DEĞİŞİKLİK TALEBİ:
            {request_text}

            Lütfen yanıtını tam olarak şu 4 başlık altında, net, profesyonel ve denetim bulgusu formatında yaz:
            ### 1. 📊 PMP & Süreç Etkisi Analizi (Kapsam, Efor, Risk)
            ### 2. 🔒 ISO 27001 Bilgi Güvenliği Değerlendirmesi
            ### 3. 🤖 ISO 42001 Yapay Zeka Yönetişim & Uyum Değerlendirmesi
            ### 4. ⚖️ Değişiklik Kontrol Kurulu (CCB) Nihai Karar Önerisi (Onay / Şartlı Onay / Red ve Risk Skoru)
            """
            response = client.models.generate_content(
                model="gemini-2.5-flash",
                contents=prompt,
            )
            return response.text
        except Exception as e:
            return f"⚠️ API Bağlantı Hatası: {str(e)}\n\nLütfen API anahtarınızı kontrol edin."

    # API Anahtarı girilmediyse akıllı kural bazlı analiz simülasyonu döner
    request_lower = request_text.lower()
    risk_score = 35
    findings = []

    if "api" in request_lower or "dış" in request_lower or "bulut" in request_lower:
        risk_score += 25
        findings.append("- **ISO 27001 Uyarısı:** Dış sistem veya API entegrasyonu tespit edildi. Veri şifreleme (TLS 1.3) ve KVKK/veri maskeleme kontrolü zorunludur.")
    if "yapay zeka" in request_lower or "ai" in request_lower or "otomatik" in request_lower:
        risk_score += 20
        findings.append("- **ISO 42001 Uyarısı:** Otonom/AI karar mekanizması içeriyor. 'Human-in-the-loop' (İnsan Onayı) ve algoritmik şeffaflık dokümantasyonu eklenmelidir.")
    if "finans" in request_lower or "satın alma" in request_lower or "maaş" in request_lower:
        risk_score += 15
        findings.append("- **PMP & Süreç Uyarısı:** Kritik finansal/operasyonel modül etkisi. Canlıya geçiş öncesi UAT (Kullanıcı Kabul Testi) ve geri dönüş (Rollback) planı şarttır.")

    if not findings:
        findings.append("- Standart süreç iyileştirmesi. Mevcut kurumsal politikalarla doğrudan çelişen kritik bir bulguya rastlanmadı.")

    decision = "🔴 RED / YÜKSEK RİSK" if risk_score >= 75 else ("🟡 ŞARTLI ONAY" if risk_score >= 50 else "🟢 ONAYLANABİLİR")

    simulated_report = f"""
### 1. 📊 PMP & Süreç Etkisi Analizi (Kapsam, Efor, Risk)
* **Kapsam Değerlendirmesi:** Talep mevcut ERP iş akışlarında modifikasyon gerektirmektedir. Kapsam kaymasını (Scope Creep) önlemek için iş analizi dokümanı imzalanmalıdır.
* **Tahmini Efor & Test:** Geliştirme + Entegrasyon + UAT süreçleri için ortalama **8-12 Adam/Gün** efor öngörülmektedir.

### 2. 🔒 ISO 27001 Bilgi Güvenliği Değerlendirmesi
* **Erişim ve Veri Güvenliği:** Rol Bazlı Erişim Kontrolü (RBAC) matrisi güncellenmelidir. Yetkisiz veri sorgulamalarına karşı loglama (audit trail) aktif edilmelidir.

### 3. 🤖 ISO 42001 Yapay Zeka Yönetişim & Uyum Değerlendirmesi
* **Şeffaflık ve İnsan Gözetimi:** Üretilen AI çıktılarının son kullanıcıya gerekçesiyle sunulması (Explainability) ve kritik onaylarda insan müdahalesi zorunludur.

### 4. ⚖️ Değişiklik Kontrol Kurulu (CCB) Nihai Karar Önerisi
* **Genel Risk Skoru:** `{risk_score} / 100`
* **Kurul Tavsiyesi:** **{decision}**
* **Tespit Edilen Spesifik Bulgular:**
{chr(10).join(findings)}
    """
    return simulated_report
