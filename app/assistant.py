class Assistant:
    def __init__(self, name):
        self.name = name

    def respond(self, message):
        return f"My name is {self.name}. You said: {message}"

# Assistant
# │
# ├── name
# ├── model
# ├── conversation history
# └── methods
#     ├── respond()
#     ├── clear_history()
#     └── ...