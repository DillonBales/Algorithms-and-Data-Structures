import turtle
import random

def tree(branch_len, size, t):
    if branch_len > 5:
        if size <= 5:
            t.color("green")
        else:
            t.color("brown")
        t.pensize(max(size,1))
        t.forward(branch_len)
        rand1 = random.randint(10,20)
        rand2 = random.randint(10,20)
        rand3 = random.randint(15,30)
        rand4 = random.randint(30,45)
        t.right(rand3)
        tree(branch_len - rand1, size - 1, t)
        t.pensize(size)
        t.left(rand4)
        tree(branch_len - rand2, size - 2, t)
        t.pensize(size)
        t.right(rand3)
        t.backward(branch_len)
        t.color("brown")
    
def main():
    t = turtle.Turtle()
    my_win = turtle.Screen()
    t.left(90)
    t.up()
    t.backward(100)
    t.down()
    t.color("brown")
    tree(75, 10, t)
    my_win.exitonclick()

main()
