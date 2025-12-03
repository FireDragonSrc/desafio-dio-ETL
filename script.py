# PASSO 1: EXTRACT
import pandas as pd
import requests
import json

url_api = 'api rodando localmente com informações do usuario' #url da api rodando no cmd
df = pd.read_csv('csv.csv')
user_ids = df['UserID'].to_list()

def get_user(id):
    clean_id = str(id).strip().replace("\n", "").replace("\r", "")
    url = f'{url_api}/users/{clean_id}'
    response = requests.get(url)
    return response.json() if response.status_code == 200 else None

users = [user for id in user_ids if (user := get_user(id)) is not None]
print(json.dumps(users, indent=2))

# PASSO 2: TRANSFORM
openai_api_key = 'api key openai' #<======================== api key openai

import openai
openai.api_key = openai_api_key

def generate_ai_news(user):
    client = openai.OpenAI(api_key=openai_api_key)
    completion = client.chat.completions.create(
        model="gpt-4o",
        messages = [
            {"role": "system", "content": "Você é um especialista em marketing bancário."},
            {"role": "user", "content": f"Crie uma mensagem para {user['name']} sobre a importancia dos investimentos (maximo de 100 caracteres)"}
        ]
    )
    return completion.choices[0].message.content.strip('\"')
for user in users:
    news = generate_ai_news(user)
    print(news)
    user['news'].append({
        "icon": "icone_generico",
        "description": news
    })

# PASSO 3: LOAD
def update_user(user):
    response = requests.put(f'{url_api}/users/{user['id']}',json=user)
    return True if response.status_code == 200 else False
for user in users:
    success = update_user(user)

