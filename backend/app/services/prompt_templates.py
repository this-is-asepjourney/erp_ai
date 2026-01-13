"""
AI Prompt Templates
Templates for Gemini AI prompts
"""

def build_data_analysis_prompt(data_type: str, data: dict) -> str:
    """Build prompt for data analysis"""
    prompt = f"""
Kamu adalah AI analyst untuk sistem ERP dan IoT. Analisis data {data_type} berikut dan berikan insights yang actionable.

Data yang tersedia:
{data}

Berikan analisis dalam format berikut:
1. **Ringkasan**: Ringkasan singkat kondisi data (2-3 kalimat)
2. **Insight Kunci**: 3-5 insight penting yang ditemukan
3. **Anomali**: Deteksi anomali atau pola tidak normal (jika ada)
4. **Rekomendasi**: Rekomendasi aksi konkret yang bisa dilakukan

Fokus pada insights yang praktis dan mudah diimplementasikan.
"""
    return prompt


def build_chat_prompt(message: str, context: dict = None) -> str:
    """Build prompt for chat with context"""
    prompt = f"""
Kamu adalah AI assistant untuk sistem ERP yang terintegrasi dengan IoT. 
Bantu user memahami data operasional mereka dan berikan insights yang berguna.

"""
    
    if context:
        prompt += f"""
Context data yang tersedia:
{context}

"""
    
    prompt += f"""
Pertanyaan user: {message}

Berikan jawaban yang:
- Akurat berdasarkan data yang tersedia
- Mudah dipahami (hindari jargon teknis yang berlebihan)
- Actionable (sertakan rekomendasi jika relevan)
- Fokus pada insight bisnis, bukan hanya angka

Jika data tidak cukup untuk menjawab, jelaskan informasi apa yang dibutuhkan.
"""
    return prompt


def build_summary_prompt(iot_data: dict, erp_data: dict) -> str:
    """Build prompt for executive summary"""
    prompt = f"""
Kamu adalah AI analyst yang membuat executive summary untuk manajemen.
Buat ringkasan eksekutif berdasarkan data operasional berikut:

**Data IoT (Sensor & Perangkat):**
{iot_data}

**Data ERP (Bisnis & Operasional):**
{erp_data}

Buat executive summary yang mencakup:

1. **Status Operasional Keseluruhan** (1-2 kalimat)
   - Kondisi umum operasional saat ini

2. **Highlight Kinerja** (2-3 poin)
   - Pencapaian atau metrik penting
   - Perbandingan dengan periode sebelumnya (jika data tersedia)

3. **Korelasi IoT & ERP** (1-2 poin)
   - Bagaimana data IoT mempengaruhi performa ERP
   - Contoh: Suhu gudang vs kualitas produk, efisiensi mesin vs output produksi

4. **Action Items** (2-3 poin prioritas)
   - Tindakan yang perlu segera dilakukan
   - Fokus pada dampak bisnis terbesar

Format: Professional, ringkas, dan fokus pada insights bisnis (bukan teknis).
"""
    return prompt


def build_anomaly_detection_prompt(data: list, metric_name: str) -> str:
    """Build prompt for anomaly detection"""
    prompt = f"""
Analisis data time-series berikut untuk metrik "{metric_name}" dan deteksi anomali:

Data: {data}

Identifikasi:
1. **Anomali**: Nilai yang significantly berbeda dari pola normal
2. **Trend**: Kecenderungan naik/turun
3. **Pola**: Pola recurring (harian, mingguan, dll)
4. **Prediksi**: Ekspektasi untuk periode berikutnya

Berikan output dalam format:
- Anomali terdeteksi: [Ya/Tidak]
- Jika ya, jelaskan lokasi dan severity
- Rekomendasi tindakan (jika ada anomali)
"""
    return prompt


def build_recommendation_prompt(current_state: dict, historical_data: dict = None) -> str:
    """Build prompt for recommendations"""
    prompt = f"""
Berdasarkan kondisi operasional saat ini, berikan rekomendasi untuk improvement:

**Kondisi Saat Ini:**
{current_state}

"""
    
    if historical_data:
        prompt += f"""
**Data Historis:**
{historical_data}

"""
    
    prompt += """
Berikan 3-5 rekomendasi yang:
1. **Specific**: Jelas dan spesifik
2. **Measurable**: Bisa diukur dampaknya
3. **Achievable**: Realistis untuk diimplementasikan
4. **Relevant**: Relevan dengan kondisi saat ini
5. **Time-bound**: Ada indikasi timeline

Format setiap rekomendasi:
- **Aksi**: Apa yang harus dilakukan
- **Alasan**: Mengapa penting
- **Dampak Ekspektasi**: Hasil yang diharapkan
- **Timeline**: Kapan sebaiknya dilakukan
"""
    return prompt
