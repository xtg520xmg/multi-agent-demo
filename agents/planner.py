
from openai import OpenAI
from config import MODEL, OPENAI_API_KEY

client = OpenAI(api_key=OPENAI_API_KEY)

def plan_task(requirement: str):
    resp = client.chat.completions.create(
        model=MODEL,
        messages=[{"role": "user", "content": f"拆解需求：{requirement}"}]
    )
    return resp.choices[0].message.content
