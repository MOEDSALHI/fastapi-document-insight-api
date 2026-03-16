from app.schemas.analyze import AnalyzeRequest, AnalyzeResponse
from app.services.llm_service import LLMService


def analyze_document(request: AnalyzeRequest) -> AnalyzeResponse:
    llm_service = LLMService()

    result = llm_service.analyze_document(
        text=request.text,
        document_type=request.document_type,
        language=request.language,
    )

    return AnalyzeResponse(
        summary=result["summary"],
        key_points=result["key_points"],
        action_items=result["action_items"],
        risks=result["risks"],
        priority=result["priority"],
    )