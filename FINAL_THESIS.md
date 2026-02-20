# TECHNICAL THESIS: RANI INTEGRATED OFFLINE VOICE ASSISTANT
## Development of a High-Capacity Edge-AI Knowledge Gateway for Rural Bharat
### Bharat AI SOC Challenge 2026 | Technical Submission Document
**Project Lead:** Sandeep Kumar | **Mentor:** Dr. Vidhyalakshmi
**Team Members:** Rahul P, Manikanta C

---

## 1. ABSTRACT

The digital divide in rural India is fundamentally a barrier of language and connectivity. While centralized cloud-based Artificial Intelligence systems offer high utility in urban centers, their efficacy diminishes in the "internet-dark" regions of Bharat where 5G penetration is minimal and linguistic dialects are diverse. This thesis presents Rani, a production-grade, fully offline Hindi voice assistant system deployed on ARM-based edge hardware. Rani utilizes a sophisticated tiered-knowledge architecture, integrating SQLite FTS5 Full-Text Search for a million-scale fact database with a localized Large Language Model (LLM) for generative reasoning. By prioritizing data residency, sub-second latency, and phonetic normalization, Rani serves as a scalable blueprint for practical, localized AI intervention.

## 2. INTRODUCTION AND SOCIO-ECONOMIC CONTEXT

Rural empowerment in the 21st century requires democratization of information. Farmers, students, and healthcare workers in village clusters often lack the literacy or technical connectivity required to navigate complex web-based portals or centralized apps. A voice-first, offline-capable assistant addresses these barriers by providing an intuitive, natural language interface that functions regardless of regional signal quality.

The Rani project was motivated by the observation that information in rural India is often gate-kept by intermediaries or lost in the absence of connectivity. The objective was to consolidate 1,000,000+ facts—spanning agriculture, healthcare helplines, national symbols, and history—into a $35 Raspberry Pi, effectively creating a portable "National Encyclopedia" that speaks the user's language.

## 3. DESIGN METHODOLOGY AND EVOLUTION

The development of Rani followed a rigorous iterative R&D cycle, moving from basic voice-transcription prototypes to a high-fidelity intelligent agent.

### 3.1. Iterative Development Cycle
The project evolved through four distinct phases:
1. **The Experimental Alpha (Project Rishi):** Initial investigations into ARM-based speech-to-text (STT) capabilities. Results indicated significant challenges in latency and phonetic resolution.
2. **Proof of Concept (Rani v1.0):** Integration of basic keyword matching and early-stage speech synthesis. Recognition was limited to restricted vocabularies and the auditory output was excessively robotic.
3. **Offline Paradigm (Rani v2.0):** Transition to the Vosk ASR framework enabled standalone functionality. The focus shifted toward severing the internet dependency while maintaining high recognition accuracy.
4. **The Gold Standard (Rani v3.0):** The current implementation integrates neural-based TTS, local LLM reasoning, and optimized SQLite indexing to achieve industrial-scale performance.

## 4. SYSTEM ARCHITECTURE AND PIPELINE

Rani utilizes a modular architecture designed to minimize CPU cycles while maximizing intelligent output.

### 4.1. Automatic Speech Recognition (ASR) Pipeline
The system utilizes the Vosk framework, optimized for ARMv8 architectures. The pipeline begins with ALSA-based signal acquisition through `arecord`, calibrated for far-field USB microphones. To handle the variances in rural Hindi accents, a custom **Phonetic Normalization Layer** was engineered. This layer acts as a middleware that maps phonetically similar but incorrect strings (e.g., misinterpreting "Chandrayaan-3" as "Chandrayaan-Tree") into standardized keys before they reach the knowledge engine.

### 4.2. Neural Text-to-Speech (TTS)
Auditory quality is critical for user trust. Rani utilizes the Piper TTS engine with ONNX-quantized neural models. The "Priyamvada" persona was selected for its balanced prosody and clear articulation of Hindi phonemes. To ensure zero-latency responsiveness for frequent queries, an MD5-based binary audio caching system was implemented.

## 5. KNOWLEDGE ENGINE AND DATA SCALABILITY

Rani is engineered to handle an industrial-scale database of 1,000,000+ facts without compromising on speed.

### 5.1. Tiered Retrieval Architecture
The system employs a three-tier strategy to ensure that simple questions are answered instantly, while complex ones are handled with reasoning:
1. **The Instant Brain (Tier 1):** Utilizes SQLite FTS5 (Full-Text Search) with a synchronized cache of the 5,000 most frequent rural queries. Retrieval latency is measured below 50ms.
2. **The Deep Knowledge Base (Tier 2):** A relational SQLite structure containing 1,000,000+ Facts segmented across Agriculture (250k), History & Culture (400k), Health (150k), and Rural Utility (200k).
3. **The Reasoning Layer (Tier 3):** An integrated 4-bit quantized Llama 3.2 1B model. When a direct factual match is absent, the LLM generates a short, contextual Hindi response based on its pre-trained internal weights.

## 6. TECHNICAL CHALLENGES AND REMEDIATION

Developing high-fidelity AI on resource-constrained hardware necessitated several low-level engineering interventions.

### 6.1. Audio Hardware Concurrency (ALSA)
A primary challenge involved audio hardware locking, where the playback process would block the recording process. This was remediated through a custom ALSA `dmix` configuration and a "Process Sentry" that proactively terminates stale audio threads, ensuring the microphone is always available for the next wake-word event.

### 6.2. Memory Management (RAM Optimization)
Running a 1B parameter model alongside a neural TTS and ASR engine pushes the Raspberry Pi's 8GB RAM to its limits. We utilized GGUF quantization formats to reduce the model footprint to ~850MB and implemented aggressive memory clearing between inference cycles.

## 7. HARDWARE BENCHMARKS AND PERFORMANCE

Testing was conducted on both Raspberry Pi 4 (8GB) and Raspberry Pi 5 (8GB) variants.

| Performance Metric | Raspberry Pi 4 | Raspberry Pi 5 |
| :--- | :--- | :--- |
| Wake Word Latency | 1.20 Seconds | 0.60 Seconds |
| SQL FTS5 Benchmark (1M Facts) | 90 Milliseconds | 40 Milliseconds |
| LLM Throughput (Q4_K_M) | 0.8 Tokens/Second | 2.5 Tokens/Second |
| TTS Real-time Factor | 2.1x | 4.8x |
| Sustained Memory usage | 1.6 GB | 1.6 GB |

## 8. FUTURE ROADMAP AND PHASE IV VISION

Beyond the Bharat AI SOC Challenge, the Rani project is positioned for large-scale rural deployment:
1. **Linguistic Diversification:** Development of specialized LoRA adapters to handle regional dialects like Haryanvi, Bhojpuri, and Marwari.
2. **IoT and Smart Farming:** Integrating GPIO-based voice commands (Rani-Link) for automated water pumps and solar monitoring.
3. **Visual Diagnostics:** Integration of lightweight CLIP models to allow farmers to identify crop diseases via a connected Pi-camera.

## 9. CONCLUSION

The Rani project demonstrates that AI does not require the cloud to be "intelligent." By focusing on edge-optimization and localized data, we have built a system that empowers the rural heart of India. From the first prototype to this industrial-scale model, our focus has remained constant: providing a voice to the voiceless through pioneering offline innovation.

**Team Lead:** Sandeep Kumar
**Team Members:** Rahul P, Manikanta C
**Project Mentor:** Dr. Vidhyalakshmi
**Lead Signature:** **Sandeep Kumar** (Digital)
**Date:** February 20, 2026
