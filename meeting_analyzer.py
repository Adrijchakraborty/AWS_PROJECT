from langchain_aws import ChatBedrockConverse
from langchain_core.output_parsers import PydanticOutputParser
from pydantic import ValidationError

from rich.console import Console
from rich.panel import Panel
from rich.markdown import Markdown

from prompts import meeting_prompt
from schemas import MeetingAnalysis

parser = PydanticOutputParser(
    pydantic_object=MeetingAnalysis
)

# console = Console()

# Load AWS Credentials
from dotenv import load_dotenv
load_dotenv()

llm = ChatBedrockConverse(
    model="mistral.mistral-small-2402-v1:0",
    region_name="us-east-1",
    temperature=0,
    max_tokens=2000
)

with open("transcript.txt", "r", encoding="utf-8") as f:
    transcript = f.read()

chain = meeting_prompt | llm | parser

try:
    response = chain.invoke({
        "transcript": transcript
    })

except ValidationError as e:
    print(e)

# Print the markdown response
# console.print(
#     Panel(
#         Markdown(response.content),
#         title="Meeting Analysis",
#         expand=False
#     )
# )
print(response)
