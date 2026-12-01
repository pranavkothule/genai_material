import bootstrap

from app.chat import OpenAIChat
from app.pdf_parser import PDFParser
from app.prompt_builder import PromptBuilder
import os

class ResumeIntelligenceExtractor:

    def __init__(self, dir_path):
        self.dir_path = dir_path

    def extract_intelligence(self):
        content = {}
        for file in os.listdir(self.dir_path):
            if file.endswith(".pdf"):
                file_path = os.path.join(self.dir_path, file)
                pdf_parser = PDFParser(file_path)
                text = pdf_parser.extract_text()

                client = OpenAIChat()
                response = client.generate_stream_reply(PromptBuilder().build_prompt(text))
                print(response)
                content[file] = response

            print(f"\nExtracted intelligence from {file}")
        with open("extracted_resume_intelligence.json", "w") as f:
            f.write(str(content))

dir_path = "D:/PRANAV/Projects/genai_material/p3_resume_intellegence_extractor/resume"
resume_extractor = ResumeIntelligenceExtractor(dir_path)
resume_extractor.extract_intelligence()

