from app.processors.pdf_processor import PDFProcessor

processor = PDFProcessor()

text = processor.extract_text(
    "uploads/0fb232a8-c18a-47d0-981b-0deef0a2c578.pdf"
)

print(text[:1000])