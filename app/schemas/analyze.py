from pydantic import BaseModel, Field, field_validator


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

    @field_validator("text")
    @classmethod
    def validate_text_not_blank(cls, value: str) -> str:
        cleaned = value.strip()
        if not cleaned:
            raise ValueError("Text must not be blank.")
        return cleaned


class AnalyzeResponse(BaseModel):
    summary: str
    key_points: list[str]
    action_items: list[str]
    risks: list[str]
    priority: str