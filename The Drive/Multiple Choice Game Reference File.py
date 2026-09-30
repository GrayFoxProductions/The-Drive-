from Question import Question

question_prompts=[
    "What transmission does Sung's 2018 Audi S4 have?\n(a)Dual Clutch/DCT Automatic\n(b)ZF8 Automatic\n(c)6 Speed Manual\n\n",
    "What color is Sung's 2018 Audi S4?\n(a)Premier White\n(b)Ibis White\n(c)Glacier White Metallic\n\n",
    "Who co-developed the engine in Sung's 2018 Audi S4?\n(a)Porsche\n(b)BMW\n(c)Mercedes Benz\n\n"
]

questions=[
    Question(question_prompts[0],"b"),
    Question(question_prompts[1],"c"),
    Question(question_prompts[2],"a"),
]

def run_test(questions):
    score=0
    for question in questions:
        answer=input(question.prompt)

        if answer==question.answer:
            score+=1

    print("You got "+ str(score)+ "/" + str(len(questions)) , "correct.")

run_test(questions)
