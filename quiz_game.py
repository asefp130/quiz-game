dict_key={ 
    "what is capital of india": "delhi",
    "what is your name":"asef",
    "which type of language python is":"programming language"

}
score=0
for questions in dict_key:
    print (questions)
    user_answer= input("your answer:")
    if dict_key[questions].lower()==user_answer.lower():
        print("right")
        score+=1
    else:
        print ("wrong")

print ("your score is :",score, "/3")