from pydantic import BaseModel, Field

class QueryRequest(BaseModel):
    query: str = Field(..., min_length=1, description="The user query to process")
    context: list[str] = Field(default_factory=list, description="Optional context for the query")

class QueryResponse(BaseModel):
    answer: str = Field(..., description="The generated answer")
    sources: list[str] = Field(default_factory=list, description="Sources used to generate the answer")
    tokens_used: int | None = Field(None, description="Metadata about token usage")
