from langchain_aws import ChatBedrockConverse
from dotenv import load_dotenv
load_dotenv()

llm = ChatBedrockConverse(
    model="mistral.mistral-small-2402-v1:0",
    region_name="us-east-1"
)

response = llm.invoke("Explain Gen AI in 2 sentences.")
print(response.content)