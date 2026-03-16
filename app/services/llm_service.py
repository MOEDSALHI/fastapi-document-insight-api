import json
from pathlib import Path

from openai import OpenAI

from app.core.config import settings


class LLMService:
    def __init__(self) -> None:
        self.client = OpenAI(
            api_key=settings.openai_api_key,
            timeout=settings.openai_timeout,
        )
        self.model = settings.openai_model

    def load_prompt_template(self, prompt_name: str) -> str:
        prompt_path = Path("app/prompts") / prompt_name
        return prompt_path.read_text(encoding="utf-8")

    def build_prompt(self, text: str, document_type: str, language: str) -> str:
        template = self.load_prompt_template("document_analysis.txt")
        return template.format(
            text=text,
            document_type=document_type,
            language=language,
        )

    def _extract_json_content(self, raw_output: str) -> str:
        cleaned = raw_output.strip()

        if cleaned.startswith("```json"):
            cleaned = cleaned.removeprefix("```json").strip()

        if cleaned.startswith("```"):
            cleaned = cleaned.removeprefix("```").strip()

        if cleaned.endswith("```"):
            cleaned = cleaned.removesuffix("```").strip()

        return cleaned

    def analyze_document(self, text: str, document_type: str, language: str) -> dict:
        prompt = self.build_prompt(
            text=text,
            document_type=document_type,
            language=language,
        )

        response = self.client.responses.create(
            model=self.model,
            input=prompt,
        )

        raw_output = response.output_text
        print(f"raw_output:\n{raw_output}")

        cleaned_output = self._extract_json_content(raw_output)
        return json.loads(cleaned_output)