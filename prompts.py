from langchain_core.prompts import PromptTemplate

meeting_prompt = PromptTemplate(
    input_variables=["transcript"],
    template="""
You are an enterprise meeting analyst.

Analyze the transcript.

Return ONLY valid JSON.

Fields:

summary : string

key_points : array of strings

action_items :
[
    {{
        "owner": string,
        "task": string,
        "deadline": string
    }}
]

decisions : array

risks : array

Transcript:

{transcript}

Return JSON only.
"""
)