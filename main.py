questions=[
    {
    "question": "behtarin bazikon footbal?",
    "options": ["A) Messi", "B) Ronlado", "c) Neymar", "D) Mbappe"],
    "answer": "A"
    },
    {
    "question": "behtarin mashin donya?",
        "options": ["A) pride", "B) BMW", "c)benz", "D) kahavar"],
        "answer": "B"
    },
    {

    "question": "behtarin keshvar donya?",
            "options": ["A) iran", "B) iran", "c) iran", "D) persia"],
            "answer": "D"
    }
]

for question in questions:
    print(question["question"])
    for option in question["options"]:
        print(option)
    user_answer=input("lotfan gozine mored nazar ro vared kon")
    if user_answer.upper() == question["answer"]:
        print("dorost!")
    else:
        print("ghalat!")



    
        
    


