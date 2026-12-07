from openai import OpenAI
import config

client = OpenAI(api_key=config.LLM_API_KEY, base_url=config.LLM_BASE_URL)

response = client.chat.completions.create(
    model=config.LLM_MODEL,
    messages=[
        {"role": "system", "content": "Say hello in one short sentence."}
    ],
)
print(response.choices[0].message.content)