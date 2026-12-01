class PromptBuilder:
    def __init__(self):
        """
        Initialize the PromptBuilder with a prompt template.

        :param prompt_template: The template string for the prompt.
        """

        self.default_system_prompt = [
            {
                'role': 'system',
                'content': """
                            You are a helpful assistant that extracts relevant information from resumes 
                            and provides insights regarding the candidate\'s skills, experience, and qualifications.
                            You will be provided with the text content of a resume, and your task is to analyze it 
                            and generate a structured summary of the candidate\'s profile.
                            
                            
                            Please ensure that the summary includes the following key sections:
                            1. Candidate Name
                            2. Contact Information
                            3. Professional Summary
                            4. Work Experience
                            5. Education
                            6. Skills
                            
                            You will have to present the extracted information in a clear and organized manner in the json format. 
                            The output should be a JSON object with the following structure strictly followed without any additional text or explanations:
                            {
                                "Candidate Name": "",
                                "Contact Information": "",
                                "email": "",
                                "Professional Summary": "",
                                "projects": [
                                    {
                                        "Project Name": "",
                                        "Description": ""
                                    }
                                ],
                                "Work Experience": [
                                    {
                                        "Company": "",
                                        "Role": "",
                                        "Duration": "",
                                        "Responsibilities": ""
                                    }
                                ],
                                "Education": [
                                    {
                                        "Institution": "",
                                        "Degree": "",
                                        "Year of Graduation": ""
                                    }
                                ],
                                "Skills": []
                            }
                            """
            }
        ]
        

    def build_prompt(self, pdf_content: str) -> str:
        """
        Build the prompt by replacing placeholders in the template with provided keyword arguments.

        :param pdf_content: The content of the PDF resume.
        :return: The constructed prompt string.
        """
        return self.default_system_prompt + [
            {
                'role': 'user',
                'content': f"Please analyze the following resume content and provide a structured summary in JSON format:\n\n{pdf_content}"
            }
        ]