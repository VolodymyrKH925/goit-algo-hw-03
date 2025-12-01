import turtle

def koch_curve(t, level, length):
    if level == 0:
        t.forward(length)
    else:
        for angle in [60, -120, 60, 0]:
            koch_curve(t, level - 1, length / 3)
            t.left(angle)

def koch_snowflake(level, length=200):
    window = turtle.Screen()
    window.bgcolor("white")

    t = turtle.Turtle()
    t.speed(0)
    t.penup()
    t.goto(-length / 2, length / 2)
    t.pendown()

    for _ in range(3):
        koch_curve(t, level, length)
        t.right(120)
    
    window.mainloop()

if __name__ == "__main__":
    try:
        level = int(input("Введіть рівень рекурсії: "))
        if level < 0:
            raise ValueError
    except ValueError:
        print("Будь ласка, введіть ціле число 0 або більше.")
        exit()

    koch_snowflake(level, 500)
