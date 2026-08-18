from google import genai
import os

class AIanalyzer:
    def __init__(self):
        self.client = genai.Client(api_key=os.getenv("GOOGLE_API_KEY"))
    def generate_cv_description(self, repo_data: dict, style = "standard") -> str:

        profilo = {"standard": "CV", "linkedin": "LinkedIn"}.get(style, "CV")
        prompt = f"""
        Sei un Senior Software Engineer e un esperto selezionatore tecnico.
        Il tuo compito è analizzare il CODICE SORGENTE REALE di una repository per capire la funzione specifica del progetto e scriverne 3 punti chiave per il profilo {profilo} del candidato.
        Dati della Repository:
        - Linguaggi rilevati: {repo_data.get('languages')}
        - Struttura completa: {repo_data.get('files')}
        - Estratti del codice sorgente reale:
        {repo_data.get('code_context')}
        REGOLE DI ANALISI:
        1. Leggi il codice fornito sopra. Identifica la logica di business specifica (es. se vedi funzioni di ridimensionamento immagini, algoritmi di cifratura, query specifiche, gestione delle sessioni, ecc.).
        2. I bullet points del profilo {profilo} NON devono essere generici. Devono riflettere esattamente le decisioni architetturali o le funzioni che vedi scritte nel codice sorgente.
        3. Usa lo schema: Verbo d'azione + Funzione tecnica specifica + Stack reale ({repo_data.get('languages')}) + Impatto (es. sicurezza, performance, manutenibilità).
        4. Sii estremamente preciso. Se il codice gestisce un database MySQL tramite PDO, scrivi "PDO/MySQL". Se usa funzioni native di PHP per i file, scrivi quello. Non inventare framework.
        """
        response = self.client.models.generate_content(
            model = "gemini-2.5-flash",
            contents=prompt,
        )
        return response.text
