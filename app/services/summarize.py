from .ai import ask_llm


def summarise_llm(request):
    prompt = (
        "Résume le texte sous forme de liste à puces. "
        f"Maximum {request.max_bullets} points. "
        "Pas d'introduction, pas de conclusion. "
        "Réponds dans la même langue que le texte."
    )

    return ask_llm(
        message=request.text,
        system_prompt=prompt,
        max_tokens=1000,
    ) 