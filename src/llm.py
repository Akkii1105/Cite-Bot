import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

client = OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key=os.getenv("OPENROUTER_API_KEY"),
)

def answer_query_with_llm(
    query: str,
    context_chunks: list,
    model_name: str = "meta-llama/llama-3.3-70b-instruct",
) -> str:
    context = "\n".join(context_chunks)
    prompt = f"Use the following context to answer the question.\n\nContext:\n{context}\n\nQuestion: {query}\nAnswer:"

    response = client.chat.completions.create(
        messages=[{"role": "user", "content": prompt}],
        model=model_name,
    )

    return response.choices[0].message.content
