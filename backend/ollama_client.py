import requests

def get_response(messages):

    response = requests.post(
        "http://localhost:11434/api/chat",
        json={
            "model": "llama3.2:3b",
            "messages": messages,
            "stream": False,
            "options": {
                "temperature": 0.2,
                "num_predict": 800,
                "top_p": 0.9
            }
        },
        timeout=300
    )

    return response.json()["message"]["content"]