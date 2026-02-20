import sys
from speech_utils import SpeechInterface
from query_processor import QueryProcessor

def main():
    print("--- Rani Voice Assistant ---")
    
    speech = SpeechInterface()
    processor = QueryProcessor()
    
    speech.speak("नमस्ते! मैं रानी हूँ। मैं आपकी क्या सहायता करूँ?")
    
    while True:
        try:
            if speech.wait_for_wake_word():
                query = speech.listen()
                if query:
                    if any(w in query.lower() for w in ['exit', 'quit', 'bye']):
                        break
                    
                    response = processor.process(query)
                    speech.speak(response)
                    
                    followup = speech.listen_followup(timeout=5)
                    if followup:
                        response = processor.process(followup)
                        speech.speak(response)
                        
        except KeyboardInterrupt:
            break
        except Exception as e:
            print(f"Error: {e}")
            continue

if __name__ == "__main__":
    main()
