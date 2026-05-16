import os
from openai import OpenAI
from hex_agent.ports.llm_port import LLMCommunicationPort

class GrokLLMAdapter(LLMCommunicationPort):
    def __init__(self, session_id: str):
        self.api_key = os.getenv("XAI_API_KEY")
        if not self.api_key:
            raise ValueError("❌ System Environment Variable Error: Missing 'XAI_API_KEY'.")
            
        self.client = OpenAI(api_key=self.api_key, base_url="https://x.ai")
        self.session_id = session_id

    def transmit_payload(self, structured_messages: list) -> str:
        try:
            response = self.client.with_options(
                headers={"x-grok-conv-id": self.session_id}
            ).chat.completions.create(
                model="grok-2-latest",
                messages=structured_messages,
                temperature=0.2
            )
            return response.choices.message.content
        except Exception as e:
            raise ConnectionError(f"🌐 [GROK LIVE TRANSITION CRASH] Network payload dropped: {str(e)}")
