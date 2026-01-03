import os
import openai
from typing import List, Dict
from dotenv import load_dotenv

load_dotenv()

class LLMService:
    def __init__(self):
        # Use OpenRouter API by setting the base URL
        openai.base_url = "https://openrouter.ai/api/v1"
        openai.api_key = os.getenv("OPENROUTER_API_KEY")

        # Model to use from OpenRouter
        self.model = os.getenv("OPENROUTER_MODEL", "microsoft/wizardlm-2-8x22b")

    def generate_response(self, prompt: str, context: str = "") -> str:
        """Generate a response using the LLM with provided context"""
        messages = [
            {
                "role": "system",
                "content": "You are a helpful assistant that answers questions based on provided documentation. Use only the information provided in the context to answer questions. If the answer is not in the context, say so clearly."
            }
        ]

        if context:
            messages.append({
                "role": "system",
                "content": f"Context information:\n{context}"
            })

        messages.append({
            "role": "user",
            "content": prompt
        })

        response = openai.chat.completions.create(
            model=self.model,
            messages=messages,
            temperature=0.7,
            max_tokens=1000,
            top_p=1,
            frequency_penalty=0,
            presence_penalty=0
        )

        return response.choices[0].message.content

    def generate_response_with_selected_text(self, prompt: str, selected_text: str) -> str:
        """Generate a response using only the selected text as context"""
        messages = [
            {
                "role": "system",
                "content": "You are a helpful assistant that answers questions based only on the selected text provided. Use only the information in the selected text to answer the question. If the answer is not in the selected text, say so clearly."
            },
            {
                "role": "system",
                "content": f"Selected text:\n{selected_text}"
            },
            {
                "role": "user",
                "content": prompt
            }
        ]

        response = openai.chat.completions.create(
            model=self.model,
            messages=messages,
            temperature=0.7,
            max_tokens=1000,
            top_p=1,
            frequency_penalty=0,
            presence_penalty=0
        )

        return response.choices[0].message.content

# Global instance
llm_service = LLMService()