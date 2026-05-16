from abc import ABC, abstractmethod

class LLMCommunicationPort(ABC):
    @abstractmethod
    def transmit_payload(self, structured_messages: list) -> str:
        pass
