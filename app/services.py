from openai import OpenAI

from app.settings import settings


def generate_response(prompt: str, lang: str = "id") -> str:
    client = OpenAI(base_url=settings.openrouter_base_url, api_key=settings.openrouter_api_key)
    completion = client.chat.completions.create(
        model="gpt-3.5-turbo",
        messages=[
            {
                "role": "system",
                "content": f"jawab dengan bahasa kode bahasa {lang}",
            },
            {
                "role": "user",
                "content": prompt,
            }
        ],
    )

    response = completion.choices[0].message.content
    return response or "No response from LLM"