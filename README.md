# 🎙️ रानी (Rani) — Offline Hindi Voice Assistant
### Bharat AI SOC Challenge | Version 3.0

Rani is a fully **offline Hindi voice assistant** built for rural India. It runs on a **Raspberry Pi 4/5**, understands spoken Hindi using **Vosk ASR**, speaks back using **Piper TTS**, and answers from a **local SQLite knowledge base** — no internet required.

---

## 📂 Project Structure

```
amd/
├── main.py                  # Entry point — main loop
├── speech_utils.py          # ASR (Vosk) + TTS (Piper) + audio management
├── info_utils.py            # Knowledge engine & search logic
├── query_processor.py       # Query routing logic
├── llm_interface.py         # Local LLM fallback (Llama 3.2)
├── import_bulk_gk.py        # CSV bulk importer for knowledge base
├── knowledge_base_bulk.csv  # Seed CSV with high-quality facts
├── knowledge_base.db        # SQLite database
├── FINAL_REPORT.md          # Technical documentation & project results
├── requirements.txt         # Project dependencies
├── apply_update.sh          # Pi deployment script
└── PUSH_UPDATE.cmd          # Windows → Pi transfer script
```

---

## 🚀 How to Start Rani on Raspberry Pi

1. **Prerequisites:** Ensure you have Vosk, Piper, and llama-cli installed on the Pi.
2. **Launch:**
```bash
python3 main.py
```
**Wake Word:** Say **"नमस्ते रानी"** to activate.

---

## 🗃️ Knowledge Base

Rani has a multi-layer knowledge system:

| Layer | Source | Speed | Capacity |
|---|---|---|---|
| **Instant Brain** | Targeted FTS5 Search | < 50ms | 5,000+ Cache |
| **Deep Brain** | SQL FTS Full Index | < 200ms | 1 Million+ Facts |
| **Reasoning Fallback** | Local Llama 3.2 1B | 5–15s | Infinite Generative |

### Adding New Facts

Add rows to `knowledge_base_bulk.csv`, then run:
```bash
python3 import_bulk_gk.py
```

CSV format:
```
english_key,hindi_key,hindi_answer,category
"sachin tendulkar","सचिन तेंदुलकर","सचिन को क्रिकेट का भगवान कहा जाता है।","Sports"
```

---

## 🔊 Audio Setup

| Component | Device | Tool |
|---|---|---|
| Microphone | USB (Jabra / Generic) | `arecord` via Vosk |
| Speaker | USB / 3.5mm | `aplay -D default` |
| TTS Engine | Piper Neural TTS | `./piper/piper` |
| ASR Engine | Vosk small-hi | `vosk-model-small-hi` |

**Audio Troubleshooting:**
```bash
# List available playback devices
aplay -l

# Test speaker
aplay -D default /usr/share/sounds/alsa/Front_Left.wav

# Kill stuck audio
pkill -x aplay; pkill -x arecord
```

---

## 🧠 ASR Fixes & Bridge Dictionary (info_utils.py)

Vosk sometimes mishears Hindi. Two correction layers exist:

1. **`asr_fixes` dict** — Maps wrong phonetic output → correct word
   - e.g. `"ट्री" → "तीन"` (for Chandrayaan-3 queries)
   
2. **`bridge` dict** — Maps Hindi terms → English DB keys
   - e.g. `"धोनी" → "mahendra singh dhoni"`
   - e.g. `"प्रधानमंत्री" → "narendra modi"`

---

## 🛠️ Deploying Updates (Windows → Pi)

```
1. Run PUSH_UPDATE.cmd on your Windows PC
   - Enter Pi IP (e.g. 192.168.29.122)
   - Enter Pi Username (e.g. raspberrypi4)
   
2. SSH into Pi and run:
   bash apply_update.sh
```

---

## 📋 Sample Questions (100_QUESTIONS_FOR_RANI.txt)

Rani can answer questions in natural Hindi such as:
- `"ताज महल कहाँ है?"` — Taj Mahal location
- `"धोनी कौन है?"` — Who is Dhoni
- `"भारत का राष्ट्रीय पशु क्या है?"` — National animal
- `"किसान कॉल सेंटर का नंबर क्या है?"` — Farmer helpline
- `"आज की तारीख क्या है?"` — Today's date (dynamic)
- `"चंद्रयान तीन क्या है?"` — Chandrayaan-3

---

## 📊 Knowledge Base Stats

| Category | Approx. Facts |
|---|---|
| General Knowledge (History, Geography) | 400,000+ |
| Agriculture & Rural | 250,000+ |
| Health & Medicine (Jan Aushadhi) | 150,000+ |
| Science & Space | 100,000+ |
| Entertainment & Sports | 50,000+ |
| Utility & Government Helplines | 50,000+ |
| **Total Production Facts** | **1,000,000+** |

---

## ⚙️ Hardware Requirements

| Component | Minimum | Recommended |
|---|---|---|
| Pi Model | Raspberry Pi 4 (4GB) | Raspberry Pi 5 (8GB) |
| Storage | 16GB SD Card | 32GB SD Card |
| Microphone | Any USB Mic | Jabra Speak 410 |
| Speaker | 3.5mm / USB Speaker | Jabra Speak 410 |

---

## 🔧 Known Limitations

1. **LLM Speed**: Llama 3.2 1B generates in ~5–15s on Pi 4; Pi 5 is faster.
2. **Hindi Numbers**: ASR sometimes mishears numbers (1, 2, 3 → एक, दो, तीन).
3. **Mixed Language**: Queries mixing English and Hindi work best with bridge mappings.

---

*Built for Bharat AI SOC Challenge — Empowering Rural India with Offline AI.*
