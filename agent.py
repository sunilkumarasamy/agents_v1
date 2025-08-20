import random

class Agent:
    def __init__(self):
        self.responses = {
            "hello": ["Hi there!", "Hello!", "Hey! How can I help?"],
            "how are you": ["I'm just a bot, but I'm doing well!", "I'm fine, thanks!"],
            "what is your name": ["I'm a simple agent.", "You can call me Jules."],
            "bye": ["Goodbye!", "See you later!", "Take care!"],
            "default": ["I don't understand. Can you rephrase?", "I'm not sure I follow.", "Could you say that again?"]
        }

    def get_response(self, user_input):
        user_input = user_input.lower()
        for key in self.responses.keys():
            if key in user_input:
                return random.choice(self.responses[key])
        return random.choice(self.responses["default"])

if __name__ == "__main__":
    agent = Agent()
    print("Agent: Hello! Type 'bye' to exit.")
    while True:
        user_input = input("You: ")
        if "bye" in user_input.lower():
            print("Agent:", agent.get_response(user_input))
            break
        print("Agent:", agent.get_response(user_input))
