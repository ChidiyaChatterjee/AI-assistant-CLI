import requests


class Assistant:
    def __init__(self, API_KEY, MODEL_NAME,APP_NAME):
        self.APP_NAME = APP_NAME
        self.API_KEY = API_KEY
        self.MODEL_NAME = MODEL_NAME

        self.session = requests.Session()
        self.session.headers.update({
            "x-goog-api-key": self.API_KEY,
            "Content-Type": "application/json",
        })

        self.history = []


    def respond(self, message):
        URL = f"https://generativelanguage.googleapis.com/v1beta/models/{self.MODEL_NAME}:generateContent"
        
        payload = {
            "contents": self.history + [
                {"role": "user", "parts": [{"text": message}]}
            ],
            "generationConfig": {
                "temperature": 0.7,
                "maxOutputTokens": 1024
            }
        }

        
        try:
            response = self.session.post(URL, json=payload, timeout=20)
        except requests.exceptions.Timeout as e1:
            print("Error:", e1)
            return "Sorry, Gemini takes too long to respond."
        except requests.exceptions.ConnectionError as e2:
            print("Error:", e2)
            return "Sorry, Connection reset, network unavailable."
        except requests.exceptions.RequestException as e3:
            print("Error:", e3)
            return "Sorry, Gemini is currently unavailable."

        try:
            response.raise_for_status()
        except requests.exceptions.HTTPError as e4:
            print("Error:", e4)
            return "Sorry, Gemini is currently unavailable."
        
        try:
            data = response.json()
        except ValueError as error:
            print("Error:", error)
            return "No response received."
        
        candidates = data.get("candidates", [])

        if candidates:
                parts = candidates[0].get("content", {}).get("parts", [])

                if parts and "text" in parts[0]:
                    self.history.extend([
                        {"role": "user", "parts": [{"text": message}]},
                        {"role": "model", "parts": [{"text": parts[0]["text"]}]},
                    ])
                    return parts[0]["text"]


        return "No response received."
        # return f"My name is {self.name}. You said: {message}"
