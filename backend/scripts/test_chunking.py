from app.chunking.text_chunker import TextChunker
from app.processors.pdf_processor import PDFProcessor

processor = PDFProcessor()
chunker = TextChunker()

text = processor.extract_text("uploads/0fb232a8-c18a-47d0-981b-0deef0a2c578.pdf")

chunks = chunker.split(text)

print(f"Chunks: {len(chunks)}")

print(chunks[0])