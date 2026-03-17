from config import *
import openai

class GPT:
    openai.api_key = OPEN_AI_KEY
    openai.api_type = OPEN_AI_TYPE
    openai.api_base = OPEN_AI_BASE
    openai.api_version = OPEN_AI_VERSION

    def generate_content(self,prompt,temperature=0,**kwargs):
        response = openai.ChatCompletion.create(
        engine=DEPLOYMENT_NAME, # engine = "deployment_name".
        messages=[
            {"role": "system", "content": prompt}
            
        ],
        temperature=temperature
    )
        return response['choices'][0]['message']['content']
    
    def generate_embeddings(self,text):
        response = openai.Embedding.create(
            input=text,
            deployment_id="textembeddingada"

        )

        return response['data'][0]['embedding']
    
    



