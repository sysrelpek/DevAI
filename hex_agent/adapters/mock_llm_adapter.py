import random
from hex_agent.ports.llm_port import LLMCommunicationPort

class MockLLMAdapter(LLMCommunicationPort):
    def __init__(self, fail_rate: float = 0.0):
        self.fail_rate = fail_rate

    def transmit_payload(self, structured_messages: list) -> str:
        if random.random() < self.fail_rate:
            raise ConnectionError("🌐 [MOCK DROP] Cloud network synchronization interrupted.")
            
        return (
            "Analyzing target configuration... I have calculated a performance improvement.\n"
            "TARGET_FILE: src/database.py\n"
            "CONTENT_START\n"
            "def calculate():\n"
            "    # Completely optimized system calculation routine\n"
            "    return 42 * 2\n"
            "CONTENT_END\n\n"
            "Apply this file modification patch to confirm compliance rules."
        )
