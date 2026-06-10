# DecodeLabs Project 1
# Rule-Based AI Chatbot
# Created by: Zoha Irfan 

print("=" * 50)
print("Welcome to Zoha's AI Chatbot")
print("Type 'bye', 'exit', or 'quit' to end the chat.")
print("=" * 50)

responses = {
    # Greetings
    "hi": "Hello! How can I help you today?",
    "hello": "Hi there! Nice to meet you.",
    "hey": "Hey! Hope you're having a great day.",
  
    "good morning": "Good morning! Have a productive day.",
    "good afternoon": "Good afternoon!",
    "good evening": "Good evening!",

    # Basic conversation
    "how are you": "I am doing great. Thanks for asking!",
    "what is your name": "I am Zoha's Rule-Based AI Chatbot.",
    "who created you": "I was created by Zoha Irfan during her AI Internship at DecodeLabs.",
    "what can you do": "I can answer simple predefined questions using rule-based logic.",
    "are you an ai": "Yes, I am a simple rule-based AI chatbot.",
    "where are you from": "I live inside this Python program.",

    # Gratitude
    "thank you": "You're welcome!",
    "thanks": "Happy to help!",

    # Knowledge
    "what is python": "Python is a programming language used in AI and software development.",
    "what is ai": "Artificial Intelligence enables machines to simulate human intelligence.",
    "what is machine learning": "Machine Learning allows systems to learn from data.",
    "what is chatbot": "A chatbot is a program that interacts with users.",

    # Fun
    "tell me a joke": "Why do programmers prefer dark mode? Because light attracts bugs!",
    "motivate me": "Keep going! Small steps lead to big success 💪",

    # Exit (optional responses)
    "bye": "Goodbye! Have a wonderful day.",
    "exit": "Goodbye! See you again.",
    "quit": "Chat ended successfully."
}

while True:
    user_input = input("\nYou: ").lower().strip()

    # EXIT CONDITION
    if user_input in ["bye", "exit", "quit"]:
        print("Bot:", responses.get(user_input))
        break

    # EMPTY INPUT CHECK
    elif user_input == "":
        print("Bot: Please type something.")

    # MAIN RESPONSE SYSTEM
    else:
        print("Bot:", responses.get(
            user_input,
            "Sorry, I don't understand that yet."
        ))

print("\nChatbot session ended.")