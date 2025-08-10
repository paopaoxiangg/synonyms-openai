from openai import OpenAI
from src.core.config import OPENAI_API_KEY
from typing import List
import json

class OpenAIService:
    def __init__(self):
        if not OPENAI_API_KEY:
            raise ValueError("OPENAI_API_KEY is not configured. Please set it in the environment variables or .env file.")
        self.client = OpenAI(api_key=OPENAI_API_KEY)

    def generate_synonyms(self, job_input: str) -> List[str]:
        '''
        Calling OpenAI Service (gpt-4o-mini) to generate 6 similar jobs
        
        Params:
        job_input string: job that requires generating similar jobs

        Output:
        List of synonyms
        '''
        
        try:
            prompt = f"""
            Generate 6 similar job titles or synonyms for the following job: "{job_input}"
            
            Requirements:
            - Return only job titles, one per line
            - Make them realistic and relevant
            - Vary the level of seniority and specificity
            - No numbering or bullet points
            - Each title should be on a separate line
            
            Job: {job_input}
            """
            
            response = self.client.chat.completions.create(
                model="gpt-4o-mini",
                messages=[
                    {"role": "system", "content": "You are a helpful assistant that generates similar job titles. Return only the job titles, one per line."},
                    {"role": "user", "content": prompt}
                ],
                max_tokens=200,
                temperature=0.7
            )
            
            # Extract the response text and split into individual job titles
            response_text = response.choices[0].message.content.strip()
            synonyms = [title.strip() for title in response_text.split('\n') if title.strip()]
            
            # Ensure we return exactly 6 synonyms, or pad/trim as needed
            if len(synonyms) > 6:
                synonyms = synonyms[:6]
            elif len(synonyms) < 6:
                # If we got fewer than 6, pad with variations
                while len(synonyms) < 6:
                    synonyms.append(f"{job_input} Specialist")
            
            return synonyms
            
        except Exception as e:
            # Return a fallback list in case of API errors
            return [
                f"Senior {job_input}",
                f"Junior {job_input}",
                f"{job_input} Specialist",
                f"{job_input} Expert",
                f"Lead {job_input}",
                f"{job_input} Professional"
            ]
