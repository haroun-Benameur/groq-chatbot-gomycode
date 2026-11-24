import os

from dotenv import load_dotenv
from groq import APIStatusError, Groq

load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

SYSTEM_PROMPT = "You are a helpful learning assistant. Explain simply."


class LLMServiceError(Exception):
	pass


def ask_llm(user_message, system_prompt=SYSTEM_PROMPT):
	try:
		response = client.chat.completions.create(
			model="openai/gpt-oss-120b", #llama-3.3-70b-versatile 
			messages=[
				{"role": "system", "content": system_prompt},
				{"role": "user", "content": user_message},
			],
			temperature=0.3,
			max_tokens=1000,
		)
	except APIStatusError as error:
		if error.status_code in (401, 403):
			raise LLMServiceError("Invalid API key") from error
		raise LLMServiceError("AI service is busy") from error

	return {
		"answer": response.choices[0].message.content,
		"model": response.model,
		"tokens_used": response.usage.total_tokens,
	}
