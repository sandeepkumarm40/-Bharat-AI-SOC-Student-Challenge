from info_utils import KnowledgeEngine
from llm_interface import LLMInterface

class QueryProcessor:
    def __init__(self):
        self.engine = KnowledgeEngine()
        self.llm = LLMInterface()

    def process(self, query):
        answer = self.engine.search(query)
        if answer:
            return answer

        if self.llm:
            return self.llm.generate(query)

        return "क्षमा करें, मुझे इसके बारे में जानकारी नहीं है।"
