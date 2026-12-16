from langchain_core.output_parsers import PydanticOutputParser
from langchain_core.prompts import ChatPromptTemplate
from .llm import get_llm
from .models import SummarizerOutput, SearchOutput


class SummarizerAgent:
    def __init__(self):
        llm = get_llm()
        self.parser = PydanticOutputParser(pydantic_object=SummarizerOutput)
        prompt = ChatPromptTemplate.from_messages(
            [
                (
                    "system",
                    "You are a precise research summarizer. Distill the detailed research notes "
                    "into a clear, well-organized, concise summary that directly answers the user's "
                    "query. Preserve key facts, numbers, and nuances without adding unsupported claims.\n\n"
                    "{format_instructions}",
                ),
                (
                    "human",
                    "User Query:\n{query}\n\n"
                    "Detailed Research Answer:\n{detailed_answer}\n\n"
                    "Sources:\n{sources}",
                ),
            ]
        ).partial(format_instructions=self.parser.get_format_instructions())
        self.chain = prompt | llm | self.parser

    def summarize(self, userQuery: str, search_output: SearchOutput) -> SummarizerOutput:
        formatted_sources = (
            "\n".join(f"- {source}" for source in search_output.sources) or "None provided"
        )
        return self.chain.invoke(
            {
                "query": userQuery or search_output.query,
                "detailed_answer": search_output.detailed_answer,
                "sources": formatted_sources,
            }
        )