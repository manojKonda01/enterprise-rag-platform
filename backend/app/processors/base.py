from abc import ABC, abstractmethod

# Every processor will expose the same API:
class DocumentProcessor(ABC):

    @abstractmethod
    def extract_text(self, file_path: str) -> str:
        pass