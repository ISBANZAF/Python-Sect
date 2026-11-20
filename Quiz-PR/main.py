import random


class Quiz:

    def Questions():

        container = {
            1: {
                "question": f"""Which word is an antonym for "ephemeral"?\n
A) Transient

B) Evanescent

C) Perpetual

D) Short-lived""",
                "answer": "c",
            },
            2: {
                "question": f"""Identify the correct sentence.\n
A) Neither of the options were suitable.

B) Neither of the options is suitable.

C) Neither of the options are suitable.

D) Neither of the options have been suitable.""",
                "answer": "b",
            },
            3: {
                "question": f"""What figure of speech is used in "The wind whispered through the trees"?\n
A) Personification

B) Simile

C) Hyperbole

D) Metaphor""",
                "answer": "a",
            },
            4: {
                "question": f"""What does the idiom "burn the midnight oil" mean?\n
A) To start a fire accidentally

B) To waste fuel

C) To wake up early in the morning

D) To work or study late into the night""",
                "answer": "d",
            },
            5: {
                "question": f"""Which of the following is a conditional conjunction?\n
A) Although

B) Therefore

C) Unless

D) Because""",
                "answer": "c",
            },
            6: {
                "question": f"""Which data structure operates on a First-In, First-Out (FIFO) basis?\n
A) Queue

B) Stack

C) Tree

D) Graph""",
                "answer": "a",
            },
            7: {
                "question": f"""In Python, what will type([]) return?\n
A) <class 'list'>

B) <class 'tuple'>

C) <class 'dict'>

D) <class 'set'>""",
                "answer": "a",
            },
            8: {
                "question": f"""What does HTTP stand for?\n
A) HighText Transfer Protocol

B) HyperText Testing Process

C) High-level Transport Protocol

D) HyperText Transfer Protocol""",
                "answer": "d",
            },
            9: {
                "question": f"""Which SQL command is used to retrieve data from a database?\n
A) GET

B) SELECT

C) FETCH

D) EXTRACT""",
                "answer": "b",
            },
            10: {
                "question": f"""What is the time complexity of accessing an element in an array by its index?\n
A) O(n)

B) O(log n)

C) O(1)

D) O(n^2)""",
                "answer": "c",
            },
            11: {
                "question": f"""Which river is the longest in the world?\n
A) Nile River

B) Amazon River

C) Mississippi River

D) Yangtze River""",
                "answer": "a",
            },
            12: {
                "question": f"""What is the capital city of Australia?\n
A) Brisbane

B) Canberra

C) Sydney

D) Melbourne""",
                "answer": "b",
            },
            13: {
                "question": f"""Mount Kilimanjaro is located in which African country?\n
A) Ethiopia

B) Kenya

C) Tanzania

D) Uganda""",
                "answer": "c",
            },
            14: {
                "question": f"""Which layer of Earth's atmosphere contains the ozone layer?\n
A) Mesosphere

B) Troposphere

C) Thermosphere

D) Stratosphere""",
                "answer": "d",
            },
            15: {
                "question": f"""Which ocean surrounds the island nation of Madagascar?\n
A) Indian Ocean

B) Atlantic Ocean

C) Arctic Ocean

D) Pacific Ocean""",
                "answer": "a",
            },
            16: {
                "question": f"""What is the hardest naturally occurring substance on Earth?\n
A) Titanium

B) Diamond

C) Quartz

D) Graphene""",
                "answer": "b",
            },
            17: {
                "question": f"""How many hearts does an octopus have?\n
A) 2

B) 4

C) 3

D) 1""",
                "answer": "c",
            },
            18: {
                "question": f"""Which planet in our solar system has the most moons?\n
A) Saturn

B) Uranus

C) Neptune

D) Jupiter""",
                "answer": "a",
            },
            19: {
                "question": f"""What element does the chemical symbol "Na" represent?\n
A) Nitrogen

B) Neon

C) Nickel

D) Sodium""",
                "answer": "d",
            },
            20: {
                "question": f"""Which year did the Titanic sink?\n
A) 1918

B) 1923

C) 1912

D) 1905""",
                "answer": "c",
            },
        }

        return container


def main():

    correct = 0
    total = 20

    quiz = Quiz
    show = quiz.Questions()

    for i in range (20):
        ques = random.choice(list (show.keys()))

        answer = input(f"{show[ques]["question"]}\n input your answer here: "  )
        if answer.lower() != show[ques]["answer"]:
            continue   
        else :
             correct += 1
        del show[ques]


    print(f"You scored: {round((correct / total)*100, 2)}%\nGot {correct} Correct and {total - correct} wrong!")




if __name__ == "__main__":
     main()