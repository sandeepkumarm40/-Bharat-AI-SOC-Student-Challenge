import vosk
import json
import os
import subprocess
import time
import hashlib

class SpeechInterface:
    def __init__(self):
        vosk.SetLogLevel(-1)
        self.base_dir = os.path.dirname(os.path.abspath(__file__))
        
        self.input_device = self._detect_input_device()
        self.output_device = "default"
        
        model_path = os.path.join(self.base_dir, "model")
        self.model = vosk.Model(model_path) if os.path.exists(model_path) else None
        
        self.piper_path = self._find_piper()
        self.voice_model = self._find_voice_model()
        self.cache_dir = os.path.join(self.base_dir, "audio_cache")
        if not os.path.exists(self.cache_dir):
            os.makedirs(self.cache_dir)

    def _find_piper(self):
        home_dir = os.path.expanduser("~")
        options = [
            os.path.join(self.base_dir, "piper", "piper"),
            os.path.join(home_dir, "amd", "piper", "piper"),
            "/usr/bin/piper"
        ]
        return next((opt for opt in options if os.path.isfile(opt)), "piper")

    def _find_voice_model(self):
        options = [
            os.path.join(self.base_dir, "piper", "hi_IN-priyamvada-medium.onnx"),
            os.path.join(self.base_dir, "piper", "hi_IN-aditi-medium.onnx")
        ]
        return next((opt for opt in options if os.path.exists(opt)), None)

    def _detect_input_device(self):
        try:
            result = subprocess.run(["arecord", "-l"], capture_output=True, text=True)
            output = result.stdout.lower()
            for line in output.split('\n'):
                if "card" in line and ("jabra" in line or "usb" in line):
                    import re
                    match = re.search(r'card (\d+):', line)
                    if match:
                        return f"plughw:{match.group(1)},0"
        except:
            pass
        return "default"

    def speak(self, text):
        if not text: return
        print(f"Rani: {text}")
        
        text_hash = hashlib.md5(text.encode()).hexdigest()
        cached_wav = os.path.join(self.cache_dir, f"{text_hash}.wav")

        if not os.path.exists(cached_wav) and self.voice_model:
            piper_dir = os.path.dirname(self.piper_path)
            env = os.environ.copy()
            env["LD_LIBRARY_PATH"] = f"{piper_dir}:{env.get('LD_LIBRARY_PATH', '')}"
            cmd = f"echo '{text}' | {self.piper_path} --model {self.voice_model} --output_file {cached_wav}"
            subprocess.run(cmd, shell=True, env=env, stderr=subprocess.DEVNULL)

        if os.path.exists(cached_wav):
            subprocess.run("pkill -x aplay", shell=True, stderr=subprocess.DEVNULL)
            subprocess.run(f"aplay -D {self.output_device} -q {cached_wav}", shell=True)

    def play_earcon(self, type="start"):
        beep_file = os.path.join(self.cache_dir, f"beep_{type}.wav")
        if os.path.exists(beep_file):
            subprocess.Popen(["aplay", "-D", self.output_device, "-q", beep_file], stderr=subprocess.DEVNULL)

    def listen(self, timeout=12):
        if not self.model: return input("You: ")
        
        cmd = ["arecord", "-D", self.input_device, "-f", "S16_LE", "-r", "16000", "-c", "1", "-t", "raw", "-q"]
        process = subprocess.Popen(cmd, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL)
        
        try:
            rec = vosk.KaldiRecognizer(self.model, 16000)
            start_time = time.time()
            while time.time() - start_time < timeout:
                data = process.stdout.read(4000)
                if len(data) == 0: break
                if rec.AcceptWaveform(data):
                    res = json.loads(rec.Result())
                    text = res.get("text", "").strip()
                    if text:
                        print(f"User: {text}")
                        process.terminate()
                        return text
            process.terminate()
        except:
            if process: process.terminate()
        return ""

    def wait_for_wake_word(self):
        if not self.model: return True
        print("\n👂 Monitoring...")
        while True:
            text = self.listen(timeout=5)
            if any(w in text.lower() for w in ["नमस्ते", "रानी", "namaste", "rani"]):
                self.play_earcon("start")
                return True
        return False

    def listen_followup(self, timeout=7):
        return self.listen(timeout=timeout)
