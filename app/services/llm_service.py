import json
import logging
from pathlib import Path

from openai import APITimeoutError, AuthenticationError, OpenAI, RateLimitError

from app.core.config import settings
from app.core.exceptions import LLMConnectionError, LLMResponseFormatError

logger = logging.getLogger(__name__)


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

        try:
            response = self.client.responses.create(
                model=self.model,
                input=prompt,
            )
        except AuthenticationError as exc:
            logger.exception("OpenAI authentication failed.")
            raise LLMConnectionError("Invalid OpenAI API key.") from exc
        except RateLimitError as exc:
            logger.exception("OpenAI quota or rate limit exceeded.")
            raise LLMConnectionError("OpenAI quota exceeded or rate limited.") from exc
        except APITimeoutError as exc:
            logger.exception("OpenAI request timed out.")
            raise LLMConnectionError("OpenAI request timed out.") from exc
        except Exception as exc:
            logger.exception("Unexpected OpenAI error.")
            raise LLMConnectionError("Unexpected error while calling OpenAI.") from exc

        raw_output = response.output_text
        logger.info("LLM raw output received.")

        if not raw_output or not raw_output.strip():
            raise LLMResponseFormatError("LLM returned an empty response.")

        cleaned_output = self._extract_json_content(raw_output)

        try:
            parsed = json.loads(cleaned_output)
        except json.JSONDecodeError as exc:
            logger.exception("Failed to decode LLM JSON output.")
            raise LLMResponseFormatError("LLM did not return valid JSON.") from exc

        return parsed