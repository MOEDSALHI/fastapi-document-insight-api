from app.schemas.analyze import AnalyzeRequest, AnalyzeResponse


def analyze_document(request: AnalyzeRequest) -> AnalyzeResponse:
    text_preview = request.text[:120].strip()

    return AnalyzeResponse(
        summary=f"Mock summary for: {text_preview}",
        key_points=[
            "Mock key point 1",
            "Mock key point 2",
        ],
        action_items=[
            "Mock action item 1",
            "Mock action item 2",
        ],
        risks=[
            "Mock risk 1",
        ],
        priority="medium",
    )