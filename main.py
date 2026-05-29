import time
score=0

questions=[
    {
        "question":"What is the capital of india ?",
        "options":["A.Delhi","B.Mumbai","C.Chennai","D.Kolkata"],
        "answer":"A"
    },
    
    {
        "question":"Which language useful for AI ?",
        "options":["A.HTML","B.CSS","C.Python","D.XML"],
        "answer":"C"
    },
    
    {
        "question":"Who is known as father of computer",
        "options":["A.Elon Musk","B.Newton","C.Charles Babbage","D.Tesla"],
        "answer":"C"
    },
    
    {
        "question":"Which company created windows",
        "options":["A.Apple","B.Google","C.Microsoft","D.Amazon"],
        "answer":"C"
    }
]

print("="*40)
print("🎮 WELCOME TO THE QUIZ GAME 🎮")
print("="*40)

name=input("\nEnter your name :")

print("\nHello",name,"Get Ready For The Quiz 🔥")
time.sleep(1)
print("\n Loading Questions....")
time.sleep(1)

for q in questions:
    print("\n"+"="*40)
    print("❓",q["question"])
    print("="*40)

    for option in q["options"]:
        print(option)
    user_answer=input("\n Enter your answer (A/B/C/D) :").upper()
    if user_answer==q["answer"]:
        print("✅ correct Answer..")
        score=score+1
    else:
        print("❌ Wrong Answer..")    
        print("Correct Answer is",q["answer"])

    time.sleep(1)   
    print("="*40) 
    print("\n🏆quiz completed🏆")
    print("="*40)
    
    print("\n",name,"Your score is :",score,"/",len(questions))
    
    if score==4:
        print("🔥Excellent Performance🔥")
    elif score>=2:
        print("👍 Good Job")    
    else:
        print("😅 Better Luck Time !")    

    again=input("\n Do you want play the quiz again ? (Yes/No) :").lower()    

    if again=="yes":
        print("\n Restart the program to paly again 🔄️")
        
    else:
        print("\n Thanks for playing ❤️")    







