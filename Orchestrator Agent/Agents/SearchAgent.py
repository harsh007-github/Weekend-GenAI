from langchain_core.output_parsers import PydanticOutputParser
from langchain_core.prompts import ChatPromptTemplate
from .llm import get_llm
from .models import SearchOutput


class SearchAgent:
    def __init__(self):
        llm = get_llm()
        self.parser = PydanticOutputParser(pydantic_object=SearchOutput)
        prompt = ChatPromptTemplate.from_messages(
            [
                (
                    "system",
                    "You are a thorough research assistant. Provide a clear, detailed, "
                    "well-structured answer to the user's query using accurate facts and "
                    "list credible source names, titles, or URLs you draw from.\n\n"
                    "{format_instructions}",
                ),
                ("human", "Research Query: {query}"),
            ]
        ).partial(format_instructions=self.parser.get_format_instructions())
        self.chain = prompt | llm | self.parser

    def search(self, userQuery: str) -> SearchOutput:
        return self.chain.invoke({"query": userQuery})