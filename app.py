import os
import gradio as gr
from groq import Groq
from duckduckgo_search import DDGS

client = Groq(api_key=os.environ.get("GROQ_API_KEY"))

def repondre_avec_web(message, historique):
    try:
        resultats = DDGS().text(message, max_results=4)
        contexte_web = "\n".join([f"- {r['title']}: {r['body']}" for r in resultats])
    except Exception:
        contexte_web = "Aucun résultat trouvé sur le web."

    prompt_systeme = (
        "Tu es un assistant IA utile qui a accès à internet. "
        "Utilise les informations récentes ci-dessous pour répondre précisément à l'utilisateur.\n\n"
        f"Résultats de recherche web :\n{contexte_web}"
    )

    completion = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {"role": "system", "content": prompt_systeme},
            {"role": "user", "content": message}
        ],
        temperature=0.5,
    )
    
    return completion.choices.message.content

interface = gr.ChatInterface(
    fn=repondre_avec_web,
    title="Mon IA connectée au Web",
    description="Pose-moi n'importe quelle question, je cherche sur internet avant de te répondre !"
)

# Configuration du port pour Render
port = int(os.environ.get("PORT", 7860))
interface.launch(server_name="0.0.0.0", server_port=port)
