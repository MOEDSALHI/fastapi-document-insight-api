from app.core.exceptions import DocumentTooLongError, LLMResponseFormatError
from app.schemas.analyze import AnalyzeRequest, AnalyzeResponse
from app.services.llm_service import LLMService

MAX_TEXT_LENGTH = 12000


def analyze_document(request: AnalyzeRequest) -> AnalyzeResponse:
    if len(request.text) > MAX_TEXT_LENGTH:
        raise DocumentTooLongError(
            f"Document too long. Maximum allowed length is {MAX_TEXT_LENGTH} characters."
        )

    llm_service = LLMService()

    result = llm_service.analyze_document(
        text=request.text,
        document_type=request.document_type,
        language=request.language,
    )

    required_keys = {"summary", "key_points", "action_items", "risks", "priority"}
    missing_keys = required_keys - result.keys()

    if missing_keys:
        raise LLMResponseFormatError(
            f"LLM response is missing required keys: {sorted(missing_keys)}"
        )

    priority = result["priority"]
    if priority not in {"low", "medium", "high"}:
        raise LLMResponseFormatError(
            "LLM response contains an invalid priority value."
        )

    return AnalyzeResponse(
        summary=result["summary"],
        key_points=result["key_points"],
        action_items=result["action_items"],
        risks=result["risks"],
        priority=priority,
    )