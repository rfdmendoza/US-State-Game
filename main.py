import turtle
from turtle import Turtle

import pandas

screen = turtle.Screen()
screen.title("U.S States Game")
screen.addshape("blank_states_img.gif")

st = Turtle()
st.hideturtle()
st.penup()
turtle.shape("blank_states_img.gif")


guessed_state = []
data = pandas.read_csv("50_states.csv")
state_data = data.state

while len(guessed_state) < 50:
    answer = screen.textinput(title=f"{len(guessed_state)}/50 States Guessed", prompt= "Input your Guess!").title()
    if answer in state_data.values:
        specific_state = data[data.state == answer]
        xpos = specific_state["x"].item()
        ypos = specific_state["y"].item()
        st.goto(xpos,ypos)
        st.write(answer)
        guessed_state.append(answer)
    if answer == "Exit":
        missed_list = [state for state in state_data if state not in guessed_state]
        missed_dict = [{'state':data[data.state == missed_list[index]].state.item(),
                        'x': data[data.state == missed_list[index]]["x"].item(),
                         'y': data[data.state == missed_list[index]]["y"].item()} for index in range(0,len(missed_list))]
        df = pandas.DataFrame(missed_dict)
        df.to_csv("Missed_state.csv", index=False)
        break


screen.exitonclick()