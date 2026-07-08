import time

def slow_print(text, delay=0.05):
    for char in text:
        print(char, end="", flush=True)     #slow printing function
        time.sleep(delay)
    print()  # Move to the next line




def Chat_Bot(questions,answers):   #chat bot function
    for x in range(len(questions)):
        questions[x]=questions[x].lower()
      
    
    slow_print("================= Chat Bot =====================\n")
    
    slow_print("Loading Chat Bot .......................\n")
    while True:
     question=input("You: ")
     question=question.lower()
     if question in questions:
      index=questions.index(question)
      slow_print("Bot is thinking .........................\n")
      print(f"Bot:{answers[index]}")
     else:
         slow_print("Sorry,I don't understand the question,Try again")
         



#Main Body

questions = [
    "Hello",
    "What is your name?",
    "How are you?",
    "Who created you?",
    "What can you do?",                  #Backend Questions
    "What is Python?",
    "What is AI?",
    "What is your favorite programming language?",
    "Tell me a joke.",
    "What time is it?",
    "Goodbye"
]
answers = [
    "Hello! How can I help you today?",
    "My name is ChatBot.",                          #Backend Answers
    "I'm doing great! Thanks for asking.",
    "I was created by a software developer Muhammad Mustafa.",
    "I can answer questions, chat with you, and help solve problems.",
    "Python is a popular programming language known for its simplicity.",
    "AI stands for Artificial Intelligence, which enables machines to perform tasks that usually require human intelligence.",
    "I like Python because it is easy to learn and powerful.",
    "Why don't programmers like nature? It has too many bugs!",
    "You can check your system clock for the current time.",
    "Goodbye! Have a wonderful day."
]


Chat_Bot(questions,answers)     #calling function