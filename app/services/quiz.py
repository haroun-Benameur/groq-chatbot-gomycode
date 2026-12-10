from .ai import ask_llm

def generate_quiz(request):
    prompt = (
        f"Crée un quiz pédagogique sur le sujet suivant : {request.topic}.\n"
        f"Génère exactement {request.num_questions} questions à choix multiples "
        "(A, B, C, D).\n"
        "Après chaque question, indique la bonne réponse.\n"
        "Ne mets pas d'introduction ni de conclusion."
    )

    return ask_llm(
        message=prompt,
        system_prompt=(
            "Tu es un assistant pédagogique spécialisé dans la création de quiz. "
            "Tu dois produire des questions claires et adaptées au sujet demandé."
        ),
        max_tokens=2000,
    )