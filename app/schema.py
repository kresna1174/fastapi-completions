from pydantic import BaseModel, Field

class CompletionRequest(BaseModel):
    message: str = Field(
        ...,
        min_length=3,
        description="Prompt message",
    ),
    lang: str

class CompletionResponse(BaseModel):
    data: str