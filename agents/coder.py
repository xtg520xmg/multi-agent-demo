
from openai import OpenAI
from config import MODEL, OPENAI_API_KEY

client = OpenAI(api_key=OPENAI_API_KEY)

def generate_code(task_steps: str):
    resp = client.chat.completions.create(
        model=MODEL,
        messages=[{"role": "user", "content": f"根据步骤生成代码：{task_steps}"}]
    )
    return resp.choices[0].message.content
