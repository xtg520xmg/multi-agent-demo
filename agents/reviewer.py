
from openai import OpenAI
from config import MODEL, OPENAI_API_KEY

client = OpenAI(api_key=OPENAI_API_KEY)

def review_code(code: str):
    resp = client.chat.completions.create(
        model=MODEL,
        messages=[{"role": "user", "content": f"评估代码：{code}"}]
    )
    return resp.choices[0].message.content
