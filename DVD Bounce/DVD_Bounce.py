import customtkinter
import time

#Window size
x_win = 1000
y_win = 600

#cube size
x_cube = 40
y_cube = 40

#initial Position and direction
x_var = x_win/2
x_dir = 0
y_var = y_win/2
y_dir = 0

#colors for cube (8 colors)
yellow ="#fcba03"
red ="#fc0303"
green ="#03fc13"
snow ="#03fc8c"
light_blue ="#03fce8"
blue ="#0324fc"
purple ="#5603fc"
pink ="#cf03fc"

# color selector
cube_color = 0

color_var = yellow

#Create window
main_app = customtkinter.CTk()
main_app.title("Hello World")
main_app.geometry(f"{x_win}x{y_win}")
main_app.resizable(False,False)  # Freezes application aspect ratio dimensions
main_app.configure(fg_color= "#171717",)

#Create cube
frame = customtkinter.CTkFrame(main_app, width=x_cube, height=y_cube, fg_color=color_var)
frame.place(x=x_var, y=y_var, anchor="center")

#Prevent the cube from getting stuck if the window is a square
if x_win == y_win:
    y_comp = 1.2
else:
    y_comp = 1



#Bounce loop
while True:
    # x loop
    if x_dir == 0:
        x_var = x_var + 1
    if x_dir == 1:
        x_var = x_var - 1
    if x_var <= 0+(x_cube/2):
        x_dir = 0
        cube_color = cube_color + 1
    if x_var >= x_win-(x_cube/2):
        x_dir = 1
        cube_color = cube_color + 1
    # y loop
    if y_dir == 0:
        y_var = y_var + y_comp
    if y_dir == 1:
        y_var = y_var - y_comp
    if y_var <= 0+(y_cube/2):
        y_dir = 0
        cube_color = cube_color + 1
    if y_var >= y_win-(y_cube/2):
        y_dir = 1
        cube_color = cube_color + 1

    # color loop
    if cube_color > 7:
        cube_color = 0

    if cube_color == 0:
        color_var = yellow

    if cube_color == 1:
        color_var = red

    if cube_color == 2:
        color_var = green

    if cube_color == 3:
        color_var = snow

    if cube_color == 4:
        color_var = light_blue

    if cube_color == 5:
        color_var = blue

    if cube_color == 6:
        color_var = purple

    if cube_color == 7:
        color_var = pink


    frame.configure(fg_color = color_var)
    frame.place(x=x_var, y=y_var, anchor="center")

    main_app.update()
    time.sleep(0.01)


main_app.mainloop()


