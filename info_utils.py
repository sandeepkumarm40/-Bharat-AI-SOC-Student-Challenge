import sqlite3
import datetime
import os

class KnowledgeEngine:
    def __init__(self, db_path="knowledge_base.db"):
        self.db_path = db_path
        self.asr_fixes = {
            "ट्री": "तीन", "फ्री": "तीन", "थ्री": "तीन",
            "सोनिया": "सोना", "गाउन": "कौन", "डर": "कहा"
        }
        self.bridge = {
            "धोनी": "mahendra singh dhoni",
            "मोदी": "narendra modi",
            "आज": "today",
            "तारीख": "today"
        }

    def search(self, query):
        query = query.lower().strip()
        for wrong, right in self.asr_fixes.items():
            query = query.replace(wrong, right)

        if any(w in query for w in ["आज", "तारीख", "today"]):
            return self._get_today()

        conn = sqlite3.connect(self.db_path)
        conn.row_factory = sqlite3.Row
        cursor = conn.cursor()
        
        try:
            search_term = self.bridge.get(query, query)
            cursor.execute("SELECT hindi_answer FROM general_knowledge WHERE english_key = ? OR hindi_key = ? LIMIT 1", (search_term, search_term))
            row = cursor.fetchone()
            if row: return row['hindi_answer']

            cursor.execute("SELECT hindi_answer FROM general_knowledge WHERE hindi_answer LIKE ? LIMIT 1", (f"%{query}%",))
            row = cursor.fetchone()
            if row: return row['hindi_answer']
        except:
            pass
        finally:
            conn.close()
        return None

    def _get_today(self):
        now = datetime.datetime.now()
        day = ["सोमवार", "मंगलवार", "बुधवार", "गुरुवार", "शुक्रवार", "शनिवार", "रविवार"][now.weekday()]
        return f"आज {now.strftime('%d/%m/%Y')} है, और दिन {day} है।"
