
import os
from groq import Groq
from dotenv import load_dotenv

# Charger les variables .env
load_dotenv()

# Récupérer la clé API
api_key = os.getenv("GROQ_API_KEY")

if not api_key:
    raise RuntimeError("GROQ_API_KEY is missing from .env")

# Créer le client Groq
client = Groq(api_key=api_key)

MODEL = "openai/gpt-oss-120b"


# Historique de la conversation
history = [
    {
        "role": "system",
        "content": (
            "You are a helpful AI learning assistant. "
            "You help students understand programming concepts. "
            "Use simple language and give examples. "
            "Always answer in French."
        )
    }
]


print("=== AI Learning Assistant ===")
print("Type 'quit' to stop the conversation.\n")


# Boucle de conversation
while True:

    question = input("You: ")

    # Arrêter la conversation
    if question.lower() == "quit":
        print("AI: Goodbye!")
        break

    # Éviter les messages vides
    if not question.strip():
        print("Please enter a message.")
        continue

    # Ajouter le message utilisateur à l'historique
    history.append({
        "role": "user",
        "content": question
    })

    try:
        # Envoyer tout l'historique au modèle
        response = client.chat.completions.create(
            model=MODEL,
            messages=history,
            max_tokens=500
        )

        # Récupérer la réponse
        answer = response.choices[0].message.content

        # Ajouter la réponse IA à l'historique
        history.append({
            "role": "assistant",
            "content": answer
        })

        # Afficher les résultats
        print("\nAI:", answer)
        print(
            "Model:", MODEL,
            "| Tokens:", response.usage.total_tokens
        )
        print()

    except Exception as e:
        print("Error:", e)
