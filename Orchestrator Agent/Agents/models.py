from pydantic import BaseModel, Field

class SearchOutput(BaseModel):
    """Detailed answer produced by the Search Agent from various sources."""
    query: str
    detailed_answer: str = Field(..., description="Comprehensive answer synthesized from retrieved sources.")
    sources: list[str] = Field(default_factory=list, description="Source titles, URLs, or references used.")


class SummarizerOutput(BaseModel):
    """Concise summary produced by the Summarizer Agent from the detailed search answer."""
    summary: str = Field(..., description="Clear, concise summary answering the user query.")


class FactCheckOutput(BaseModel):
    """Confidence score (0-10) and final summary returned by the Fact-Check Agent."""
    confidence_score: float = Field(
        ...,
        ge=0.0,
        le=10.0,
        description="Confidence score out of 10 for how accurate and well-supported the summary is.",
    )
    reasoning: str = Field(..., description="Brief explanation of the confidence score.")
    final_summary: str = Field(..., description="Final summary returned after fact-checking.")


class ResearchState(BaseModel):
    """Shared state coordinated by the Research Orchestrator."""
    query: str
    search_output: SearchOutput | None = None
    summarizer_output: SummarizerOutput | None = None
    factcheck_output: FactCheckOutput | None = None