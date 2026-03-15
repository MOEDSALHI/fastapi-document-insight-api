from pydantic import BaseModel, Field


class AnalyzeRequest(BaseModel):
    text: str = Field(..., min_length=1, description="Document content to analyze")
    document_type: str = Field(
        default="generic",
        description="Document type, for example: generic, email, meeting_notes, report",
    )
    language: str = Field(
        default="fr",
        description="Document language, for example: fr or en",
    )


class AnalyzeResponse(BaseModel):
    summary: str
    key_points: list[str]
    action_items: list[str]
    risks: list[str]
    priority: str