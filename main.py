from tkinter import *
from tkinter import messagebox

root = Tk()
root.title("Student Assessment Platform")
root.geometry("900x700")
root.configure(bg="#dff6ff")

score = 0
current = 0
time_left = 15
timer_running = False

student_name = StringVar()
selected_subject = StringVar()
selected_answer = StringVar()


quiz_data = {

"Math":[
{"q":"5 + 3 = ?","options":["6","8","10"],"answer":"8"},
{"q":"12 - 5 = ?","options":["7","5","8"],"answer":"7"},
{"q":"6 × 2 = ?","options":["10","12","14"],"answer":"12"},
{"q":"Square root of 25?","options":["3","5","7"],"answer":"5"},
{"q":"10 + 15 = ?","options":["20","25","30"],"answer":"25"}
],

"Science":[
{"q":"Planet we live on?","options":["Mars","Earth","Jupiter"],"answer":"Earth"},
{"q":"Water formula?","options":["CO2","H2O","O2"],"answer":"H2O"},
{"q":"Largest planet?","options":["Earth","Jupiter","Venus"],"answer":"Jupiter"},
{"q":"Plants prepare food by?","options":["Photosynthesis","Respiration","Digestion"],"answer":"Photosynthesis"},
{"q":"Sun is a?","options":["Planet","Star","Moon"],"answer":"Star"}
],

"English":[
{"q":"Plural of Child?","options":["Childs","Children","Childes"],"answer":"Children"},
{"q":"Opposite of Big?","options":["Large","Small","Heavy"],"answer":"Small"},
{"q":"Past tense of Go?","options":["Goed","Went","Gone"],"answer":"Went"},
{"q":"Synonym of Happy?","options":["Sad","Joyful","Angry"],"answer":"Joyful"},
{"q":"Apple is a?","options":["Fruit","Animal","Vehicle"],"answer":"Fruit"}
]

}

Label(
root,
text="Student Assessment Platform",
font=("Arial",28,"bold"),
bg="#dff6ff",
fg="navy"
).pack(pady=20)


Label(
root,
text="Student Name",
font=("Arial",18,"bold"),
bg="#dff6ff",
fg="navy"
).pack()


Entry(
root,
textvariable=student_name,
font=("Arial",18),
width=35,
bd=4,
justify="center",
relief="solid"
).pack(pady=10)


Label(
root,
text="Select Subject",
font=("Arial",18,"bold"),
bg="#dff6ff",
fg="navy"
).pack()


subject_menu = OptionMenu(
root,
selected_subject,
"Math",
"Science",
"English"
)

subject_menu.config(
font=("Arial",16),
width=15
)

subject_menu.pack(pady=10)

selected_subject.set("Math")


timer_label=Label(
root,
font=("Arial",18,"bold"),
bg="#dff6ff",
fg="red"
)


progress_label=Label(
root,
font=("Arial",18,"bold"),
bg="#dff6ff",
fg="purple"
)


question_label=Label(
root,
font=("Arial",18),
bg="#dff6ff",
wraplength=700
)


r1=Radiobutton(
root,
variable=selected_answer,
bg="#dff6ff",
font=("Arial",14)
)

r2=Radiobutton(
root,
variable=selected_answer,
bg="#dff6ff",
font=("Arial",14)
)

r3=Radiobutton(
root,
variable=selected_answer,
bg="#dff6ff",
font=("Arial",14)
)



def countdown():

    global time_left,timer_running

    if timer_running:

        timer_label.config(
        text=f"Time Left: {time_left}"
        )

        if time_left>0:

            time_left-=1

            root.after(
            1000,
            countdown
            )

        else:

            submit_quiz()



def load_question():

    questions=quiz_data[
    selected_subject.get()
    ]

    total=len(questions)

    q=questions[current]

    progress_label.config(
    text=f"Question {current+1}/{total}"
    )

    question_label.config(
    text=q["q"]
    )

    selected_answer.set("")

    r1.config(
    text=q["options"][0],
    value=q["options"][0]
    )

    r2.config(
    text=q["options"][1],
    value=q["options"][1]
    )

    r3.config(
    text=q["options"][2],
    value=q["options"][2]
    )



def next_question():

    global current,score

    questions=quiz_data[
    selected_subject.get()
    ]

    if selected_answer.get()==questions[current]["answer"]:
        score+=1

    current+=1

    if current<5:

        load_question()

    else:

        next_btn.pack_forget()

        submit_btn.pack(pady=15)



def start_quiz():

    global score,current,time_left,timer_running

    score=0
    current=0
    time_left=20

    start_btn.pack_forget()

    timer_label.pack()
    progress_label.pack(pady=10)
    question_label.pack(pady=20)

    r1.pack()
    r2.pack()
    r3.pack()

    next_btn.pack(pady=20)

    timer_running=True

    countdown()

    load_question()



def submit_quiz():

    global score,timer_running

    timer_running=False

    questions=quiz_data[
    selected_subject.get()
    ]

    if current<5:

        if selected_answer.get()==questions[current]["answer"]:
            score+=1

    total=len(questions)

    percentage=(score/total)*100

    result=f"""

Student : {student_name.get()}

Subject : {selected_subject.get()}

Marks : {score}/{total}

Percentage : {percentage:.0f}%

"""

    messagebox.showinfo(
    "Progress Report",
    result
    )



start_btn=Button(
root,
text="Start Quiz",
font=("Arial",14,"bold"),
bg="green",
fg="white",
width=18,
height=2,
command=start_quiz
)

start_btn.pack(pady=30)


next_btn=Button(
root,
text="Next",
font=("Arial",14,"bold"),
bg="blue",
fg="white",
width=18,
height=2,
command=next_question
)


submit_btn=Button(
root,
text="Submit",
font=("Arial",14,"bold"),
bg="orange",
fg="white",
width=18,
height=2,
command=submit_quiz
)


root.mainloop()