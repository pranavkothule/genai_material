from pypdf import PdfReader

class PDFParser:
    
    def __init__(self, file_path):
        self.file_path = file_path

    def extract_text(self):
        reader = PdfReader(self.file_path)
        text = ""
        for page in reader.pages:
            text += page.extract_text() + "\n"
        return text