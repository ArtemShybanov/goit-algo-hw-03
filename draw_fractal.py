import turtle


def koch_curve(t: turtle.Turtle, order: int, size: float) -> None:
    if order == 0:
        t.forward(size)
    else:
        for angle in (60, -120, 60, 0):
            koch_curve(t, order - 1, size / 3)
            t.left(angle)


def draw_koch_snowflake(order: int, size: int = 300) -> None:
    window = turtle.Screen()
    window.bgcolor("white")

    t = turtle.Turtle()
    t.speed(0)
    t.hideturtle()
    t.penup()
    t.goto(-size / 2, size / 3)
    t.pendown()

    # 3 sides of the snowflake
    for _ in range(3):
        koch_curve(t, order, size)
        t.right(120)

    window.mainloop()


if __name__ == "__main__":
    # Ask user for recursion level
    while True:
        try:
            level = int(input("Point level of recursion: "))
            if level < 0:
                raise ValueError
            break
        except ValueError:
            print("Only not negative acepts!")

    draw_koch_snowflake(level)