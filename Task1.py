import random

def fate_bot():
    print("🔮 Fate-Bot 9000: The spirits have booted up. (Type 'exit' to leave the realm) 🔮\n")
    
    # Pool of dramatic fallback responses to keep things fresh
    fallbacks = [
        "The spirits are yawning. Ask something else, like about your 'love' or 'money'!",
        "A dark cloud blocks my vision. Rephrase your mortal query!",
        "The crystal ball is buffering... Try asking about your 'destiny'!"
    ]

    while True:
        user_input = input("You: ").lower().strip()
        
        if user_input == "exit":
            print("Fate-Bot: *Vanishes in a puff of low-budget purple smoke* Farewell!")
            break
            
        # Rule 1: Greetings
        elif any(word in user_input for word in ["hi", "hello", "hey", "greetings"]):
            print("Fate-Bot: Hark! Who dares disturb the digital ether? Speak, mortal!")
            
        # Rule 2: Romance / Love
        elif any(word in user_input for word in ["love", "crush", "date", "marry", "romance"]):
            print("Fate-Bot: *Gasp* The stars whisper... your love life is currently in 'Read Receipt' status. Patience, traveler!")
            
        # Rule 3: Wealth / Career
        elif any(word in user_input for word in ["money", "rich", "job", "career", "cash"]):
            print("Fate-Bot: I see great wealth in your future! ...Wait, no, that's just a pending charge on your card. Budget wisely!")
            
        # Rule 4: Future predictions
        elif any(word in user_input for word in ["destiny", "future", "predict", "happen"]):
            print("Fate-Bot: The threads of fate are tangled like cheap headphones. A major plot twist awaits you this week!")
            
        # Rule 5: Catch-all Fallback
        else:
            print(f"Fate-Bot: {random.choice(fallbacks)}")
            
        print("-" * 50)

# Run the chatbot
if __name__ == "__main__":
    fate_bot()