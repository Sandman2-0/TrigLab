import customtkinter as ctk
from unit_circle import show_unit_circle
from trig_graphs import show_trig_graphs
from right_triangle import show_right_triangle
from converter import show_converter

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

app = ctk.CTk()
app.title("TrigLab")
app.geometry("1100x700")
app.minsize(1000, 700)

#Configure the window layout
app.grid_columnconfigure(1, weight=1)
app.grid_rowconfigure(0, weight=1)

#Create the sidebar
sidebar = ctk.CTkFrame(app, width=200, corner_radius=0)
sidebar.grid(row=0, column=0, sticky="nsew")
sidebar.grid_propagate(False)
sidebar.grid_columnconfigure(0, weight=1)

#Create the main content area
content = ctk.CTkFrame(app, corner_radius=10)
content.grid(row=0, column=1, sticky="nsew", padx=15, pady=15)

#Application title
title = ctk.CTkLabel(
    sidebar,
    text="TrigLab",
    font=("Arial", 30, "bold")
)
title.grid(row=0, column=0, padx=20, pady=30)

#Switch between pages
def show_page(page_name):
    for widget in content.winfo_children():
        widget.destroy()

    if page_name == "Unit Circle":
        show_unit_circle(content)

    elif page_name == "Trig Graphs":
        show_trig_graphs(content)

    elif page_name == "Right Triangle":
        show_right_triangle(content)

    elif page_name == "Angle Converter":
        show_converter(content)

#Navigation buttons
pages = [
    "Unit Circle",
    "Trig Graphs",
    "Right Triangle",
    "Angle Converter"
]

for i, page in enumerate(pages):
    button = ctk.CTkButton(
        sidebar,
        text=page,
        height=40,
        command=lambda name=page: show_page(name)
    )
    button.grid(row=i+1, column=0, padx=15, pady=8, sticky="ew")

#Display the default page
show_page("Unit Circle")

app.mainloop()