from groq import Groq
import config


def ask_llm(question, found, api_key):
    context = "\n\n".join(f"[{c['source']}]\n{c['text']}" for c in found)
    system = ("You are a university help desk. Answer only from the context. "
              f"If the answer is not there, reply exactly: {config.NOT_FOUND}")
    reply = Groq(api_key=api_key).chat.completions.create(
        model=config.LLM_MODEL,
        temperature=0,
        messages=[
            {"role": "system", "content": system},
            {"role": "user", "content": f"Context:\n{context}\n\nQuestion: {question}"},
        ],
    )
    return reply.choices[0].message.content
