import turtle

screen = turtle.Screen()
screen.setup(0.5, 0.5)
screen.title("game")
screen.bgcolor("gray")

pen = turtle.Turtle()
pen.color("black")
pen.speed(0)
pen.hideturtle()
pen.pensize(7)

pen1 = turtle.Turtle()
pen1.color("blue")
pen1.speed(3)
pen1.hideturtle()
pen1.pensize(7)


pen2 = turtle.Turtle()
pen2.color("yellow")
pen2.speed(3)
pen2.hideturtle()
pen2.pensize(7)

def draw_field():
    y = 150
    for _ in range(3):
        pen.penup()
        pen.goto(-150, y)
        pen.pendown()
        for _ in range(3):
            for _ in range(4):
                pen.forward(100)
                pen.right(90)
            pen.forward(100)
        y -= 100

draw_field()

def draw_x(x, y):
    pen1.penup()
    pen1.goto(x, y)
    pen1.pendown()
    pen1.goto(x + 100, y - 100)
    pen1.penup()
    pen1.goto(x + 100, y)
    pen1.pendown()
    pen1.goto(x, y - 100)

def draw_o(x, y):
    pen2.penup()
    pen2.goto(x + 50, y - 100)
    pen2.pendown()
    pen2.circle(50)

flag_variable = ["cross"]
list_turn = [
    0, 0, 0,
    0, 0, 0,
    0, 0, 0
]

win1 = [0, 1, 2]
win2 = [0, 4, 8]
win3 = [0, 3, 6]
win4 = [3, 4, 5]
win5 = [6, 7, 8]
win6 = [6, 4, 2]
win7 = [8, 4, 0]
win8 = [1, 4, 7]
win9 = [2, 5, 8]

def check_win():
    all_wins = [win1, win2, win3, win4, win5, win6, win7, win8, win9]

    for win in all_wins:
        if list_turn[win[0]] == list_turn[win[1]] == list_turn[win[2]] != 0:
            winner = list_turn[win[0]]
            pen.penup()
            if winner == "cross":
                pen.goto(-120, 180)
                pen.write("Хрестики виграли!", font=("Futura", 30,))
              
            elif winner == "zero":
                pen.goto(-120, 180)
                pen.write("Нулики виграли!", font=("Futura", 30,))
                
                
def click(x, y):
    if -150 < x < -50:
        cell_x = -150
        cell_index = 0
    elif -50 < x < 50:
        cell_x = -50
        cell_index = 1
    elif 50 < x < 150:
        cell_x = 50
        cell_index = 2


    if 50 < y < 150:
        cell_y = 150
    elif -50 < y < 50:
        cell_y = 50
        cell_index += 3
    elif -150 < y < -50:
        cell_y = -50
        cell_index += 6
    
        

    if list_turn[cell_index] == 0:
        if flag_variable[0] == "cross":
            draw_x(cell_x, cell_y)
            flag_variable[0] = "zero"
            list_turn[cell_index] = "cross"
        elif flag_variable[0] == "zero":
            draw_o(cell_x, cell_y)
            flag_variable[0] = "cross"
            list_turn[cell_index] = "zero"

        check_win()
screen.onclick(click)
screen.mainloop()