import subprocess
import os

class LLMInterface:
    def __init__(self):
        self.base_dir = os.path.dirname(os.path.abspath(__file__))
        self.model_path = os.path.join(self.base_dir, "model_llm", "llama-3.2-1b-instruct.Q4_K_M.gguf")

    def generate(self, prompt):
        if not os.path.exists(self.model_path):
            return None
            
        cmd = [
            "./llama_bin/llama-cli",
            "-m", self.model_path,
            "-p", f"You are Rani, a helpful assistant. Answer in 1 short Hindi sentence: {prompt}",
            "-n", "64", "--quiet"
        ]
        
        try:
            result = subprocess.run(cmd, capture_output=True, text=True, timeout=15)
            response = result.stdout.strip()
            return response if response else None
        except:
            return None

    def start_server(self):
        pass

    def stop_server(self):
        pass
