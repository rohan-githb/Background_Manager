import ollama
user_mood = input("HOW DO U FEEL TODAY SIR, HOW MAY I SET YOUR BACKGROUND TODAY ?? ")
def generate_response (prompt):
    try:
        response = ollama.chat(
            model='gemma3:1b',
            messages=[
                {
                    'role':'You are a helpfull assistant whose duty is to take user preferance for background according to his mood and change it into a theme.Select Key word that most accruately descirbes the user intent for background options',
                    'content':prompt,   
                },
            ]
        )
        return response['message']['content']
    except Exception as e:
        return f"Error could ge the LLM \n {e}"
    


  
print("THINKING......")
ai_response = generate_response(user_mood)
print(ai_response)


