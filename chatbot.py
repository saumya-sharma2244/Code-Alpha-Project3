import sys
import random
from datetime import datetime

# Color Codes using ANSI Escape Sequences
COLORS = {
    "default": "\033[0m",
    "green": "\033[92m",
    "blue": "\033[94m",
    "cyan": "\033[96m",
    "yellow": "\033[93m",
    "magenta": "\033[95m",
    "red": "\033[91m",
    "bold": "\033[1m"
}

# Current active theme color
current_color = COLORS["default"]

# Predefined Rules and Knowledge Base (With Added Responses)
CHATBOT_RESPONSES = {
    "greetings": (
        ["hello", "hi", "hey", "greetings", "good morning", "good evening", "good afternoon"],
        "Hello! I am your advanced AI assistant from IncodeVision. How can I help you today?"
    ),
    "identity": (
        ["who are you", "your name", "what are you", "what is your purpose", "what do you do","tell me about yourself"],
        "I am a multi-featured AI chatbot designed to help you learn and interact easily!"
    ),
    "creator": (
        ["who created you", "who made you", "who is your developer"],
        "I was created as an interactive programming project using Python to showcase text matching and NLP foundations."
    ),
    "status": (
        ["how are you", "how's it going", "are you doing well", "whats up","how are you doing"],
        "I am doing fantastic! Just waiting around to process data or chat with you. How are you doing?"
    ),
    "user_wellbeing": (
        ["i am fine", "i am good", "doing well", "i'm good", "great"],
        "That's wonderful to hear! Keeping a positive vibe is always a good thing."
    ),
    "joke": (
        ["joke", "make me laugh", "tell a joke"],
        "Why don't scientists trust atoms? Because they make up everything!"
    ),
    "ai_info": (
        ["what is ai", "artificial intelligence", "about ai"],
        "Artificial Intelligence (AI) is a branch of computer science dedicated to creating systems "
        "capable of performing tasks that typically require human intelligence, such as learning, reasoning, and problem-solving."
    ),
    "ml_info": (
        ["what is ml", "machine learning", "about ml"],
        "Machine Learning (ML) is a subset of AI. It focuses on building systems that learn from data "
        "and improve their performance over time without being explicitly programmed to do so."
    ),
    "incode_vision": (
        ["incodevision", "incode vision", "internship site", "about incode"],
        "IncodeVision is a trusted platform for skill-based virtual internships! It offers 100% online, "
        "comprehensive internship programs in tracks like AI/ML Engineering, Full Stack Web Development (MERN), "
        "and Data Science to help students bridge the gap between education and real-world tech careers."
    ),
    "help": (
        ["help", "commands", "what can you do"],
        "Here are things you can ask me:\n"
        " 1. Learn about technology: Ask 'What is AI?' or 'What is Machine Learning?'\n"
        " 2. Platform info: Ask about 'Incode Vision' or 'Who created you?'\n"
        " 3. Utilities: Type 'weather' or 'date' / 'time'.\n"
        " 4. Styling: Type 'change color' to switch terminal themes.\n"
        " 5. To quit: Type 'exit' or 'bye'."
    ),
    "goodbye": (
        ["bye", "goodbye", "exit", "quit"],
        "Goodbye! Thank you for using the advanced chatbot. Have a great day!"
    )
}

def handle_date_time():
    """Fetches and formats the current real-world local system date and time."""
    now = datetime.now()
    # Format: Tuesday, July 07, 2026 - 10:05 PM
    formatted_date_time = now.strftime("%A, %B %d, %Y at %I:%M %p")
    return f"🕒 The current live time and date is: {formatted_date_time}"

def handle_weather():
    """Simulates a weather detection system dynamically."""
    print(f"\n{COLORS['bold']}☁️  Weather Detection System ☁️{current_color}")
    city = input("Enter the name of the city: ").strip()
    if not city:
        return "City name cannot be blank."
        
    conditions = ["Sunny ☀️", "Partly Cloudy ⛅", "Heavy Rain 🌧️", "Clear Sky 🌤️", "Windy 💨"]
    temp = random.randint(15, 38)
    humidity = random.randint(40, 90)
    
    return (f"Retrieving atmospheric data for {city.title()}...\n"
            f"📍 Location: {city.title()}\n"
            f"🌡️  Temperature: {temp}°C\n"
            f"🌦️  Condition: {random.choice(conditions)}\n"
            f"💧 Humidity: {humidity}%")

def handle_color_change():
    """Changes the structural output color of the terminal interaction."""
    global current_color
    print(f"\n{COLORS['bold']}🎨 Color Changing Menu 🎨{current_color}")
    print("Available colors: Green, Blue, Cyan, Yellow, Magenta, Red, Default")
    chosen = input("Choose a text color: ").strip().lower()
    
    if chosen in COLORS:
        current_color = COLORS[chosen]
        return f"Theme successfully changed to {chosen.upper()}!"
    else:
        return "Invalid color chosen. Keeping current color."

def get_chatbot_response(user_input):
    processed_input = user_input.lower().strip()
    
    # Intercept Date & Time requests
    if any(word in processed_input for word in ["date", "time", "clock", "day is it"]):
        return handle_date_time(), "utility"
    
    # Intercept specialized features before processing standard dictionary queries
    if "weather" in processed_input or "temperature" in processed_input:
        return handle_weather(), "utility"
    
    if "change color" in processed_input or "color changing" in processed_input:
        return handle_color_change(), "utility"
        
    # Text matching against knowledge base entries
    for intent, (triggers, response) in CHATBOT_RESPONSES.items():
        for trigger in triggers:
            if trigger in processed_input:
                return response, intent
                
    return ("I'm sorry, I don't know much about that yet. "
            "Type 'help' to see my available interactive commands."), "unknown"

def start_chatbot():
    print(f"{COLORS['bold']}================================================={COLORS['default']}")
    print(f"         🤖 ADVANCED FEATURE-RICH CHATBOT 🤖       ")
    print(f"{COLORS['bold']}================================================={COLORS['default']}")
    print("Chatbot: Hello! I've loaded features for AI/ML, Weather, Colors, Date/Time, and IncodeVision info.")
    print("Type 'help' to view command layout guidelines.\n")
    
    while True:
        try:
            user_msg = input(f"{COLORS['bold']}You:{COLORS['default']} ")
        except (KeyboardInterrupt, EOFError):
            print(f"\n{current_color}Chatbot: Goodbye!{COLORS['default']}")
            break
            
        if not user_msg.strip():
            continue
            
        response, intent = get_chatbot_response(user_msg)
        
        # Display the output wrapped inside the selected theme configuration
        print(f"{current_color}Chatbot: {response}{COLORS['default']}\n")
        
        if intent == "goodbye":
            break

if __name__ == "__main__":
    start_chatbot()