import math
import customtkinter as ctk
import numpy as np
from matplotlib.figure import Figure
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg

def calculate_triangle(angle, known_side, length):
    #Validate the given angle and side length
    if angle <= 0 or angle >= 90:
        raise ValueError("Angle must be between 0 and 90 degrees")

    if length <= 0:
        raise ValueError("Side length must be positive")

    #Convert degrees to radians
    radians = math.radians(angle)

    #Calculate sides based on the known side
    if known_side == "hypotenuse":
        hypotenuse = length
        adjacent = hypotenuse*math.cos(radians)
        opposite = hypotenuse*math.sin(radians)

    elif known_side == "adjacent":
        adjacent = length
        hypotenuse = adjacent/math.cos(radians)
        opposite = adjacent*math.tan(radians)

    elif known_side == "opposite":
        opposite = length
        hypotenuse = opposite/math.sin(radians)
        adjacent = opposite/math.tan(radians)

    else:
        raise ValueError("Invalid side name")

    #Calculate additional triangle properties
    area = (adjacent * opposite) / 2
    perimeter = adjacent + opposite + hypotenuse
    other_angle = 90 - angle

    return adjacent, opposite, hypotenuse, area, perimeter, other_angle

def show_right_triangle(parent):
    #Page heading
    ctk.CTkLabel(
        parent,
        text="Right Triangle",
        font=("Arial", 28, "bold")
    ).pack(pady=(15, 5))

    ctk.CTkLabel(
        parent,
        text="Explore the relationship between angles and side lengths.",
        text_color="#A0A0A0"
    ).pack(pady=(0, 10))

    #Matplotlib figure
    figure = Figure(figsize=(6, 3), dpi=100)
    figure.patch.set_facecolor("#202020")

    ax = figure.add_subplot(111)

    figure.subplots_adjust(
        left=0.05,
        right=0.95,
        top=0.95,
        bottom=0.05
    )

    canvas = FigureCanvasTkAgg(figure, master=parent)

    canvas.get_tk_widget().configure(
        bg="#202020",
        highlightthickness=0,
        height=1
    )

    canvas.get_tk_widget().pack(
        fill="both",
        expand=True,
        padx=20,
        pady=5
    )

    #Angle control
    angle_label = ctk.CTkLabel(
        parent,
        text="Reference Angle: 35°",
        font=("Arial", 16, "bold")
    )
    angle_label.pack(pady=3)

    angle_slider = ctk.CTkSlider(
        parent,
        from_=5,
        to=85,
        number_of_steps=80,
        command=lambda value: update_triangle()
    )
    angle_slider.set(35)
    angle_slider.pack(fill="x", padx=40, pady=5)

    #Known side selection
    ctk.CTkLabel(
        parent,
        text="Known Side",
        font=("Arial", 14, "bold")
    ).pack(pady=(5, 0))

    side_selector = ctk.CTkSegmentedButton(
        parent,
        values=["adjacent", "opposite", "hypotenuse"],
        command=lambda value: update_triangle()
    )
    side_selector.set("hypotenuse")
    side_selector.pack(pady=5)

    #Known side length control
    length_label = ctk.CTkLabel(
        parent,
        text="Known Side Length: 10.0",
        font=("Arial", 16, "bold")
    )
    length_label.pack(pady=3)

    length_slider = ctk.CTkSlider(
        parent,
        from_=1,
        to=20,
        number_of_steps=190,
        command=lambda value: update_triangle()
    )
    length_slider.set(10)
    length_slider.pack(fill="x", padx=40, pady=5)

    #Results container
    results = ctk.CTkFrame(
        parent,
        fg_color="transparent"
    )
    results.pack(fill="x", padx=20, pady=5)

    for column in range(3):
        results.grid_columnconfigure(column, weight=1)

    result_labels = {}

    properties = [
        ("Adjacent", "#60A5FA"),
        ("Opposite", "#34D399"),
        ("Hypotenuse", "#FBBF24"),
        ("Area", "#A0A0A0"),
        ("Perimeter", "#A0A0A0"),
        ("Other Angle", "#A0A0A0")
    ]

    #Generate result cards
    for i, (name, colour) in enumerate(properties):

        card = ctk.CTkFrame(results, corner_radius=10)

        card.grid(
            row=i//3,
            column=i%3,
            sticky="ew",
            padx=5,
            pady=4
        )

        ctk.CTkLabel(
            card,
            text=name,
            text_color=colour,
            font=("Arial", 13, "bold")
        ).pack(pady=(5, 0))

        label = ctk.CTkLabel(
            card,
            text="",
            font=("Arial", 20, "bold")
        )
        label.pack(pady=(0, 5))

        result_labels[name] = label

    #Update triangle visualization
    def update_triangle():

        angle = angle_slider.get()
        known_side = side_selector.get()
        length = length_slider.get()

        #Call mathematical backend
        adjacent, opposite, hypotenuse, area, perimeter, other_angle = (
            calculate_triangle(angle, known_side, length)
        )

        #Clear previous visualization
        ax.clear()

        ax.set_facecolor("#202020")
        ax.set_aspect("equal")
        ax.axis("off")

        #Fill the triangle interior
        ax.fill(
            [0, adjacent, adjacent],
            [0, 0, opposite],
            color="#60A5FA",
            alpha=0.08
        )

        #Draw adjacent side
        ax.plot(
            [0, adjacent],
            [0, 0],
            color="#60A5FA",
            linewidth=3
        )

        #Draw opposite side
        ax.plot(
            [adjacent, adjacent],
            [0, opposite],
            color="#34D399",
            linewidth=3
        )

        #Draw hypotenuse
        ax.plot(
            [0, adjacent],
            [0, opposite],
            color="#FBBF24",
            linewidth=3
        )

        #Determine the visualization scale
        size = max(adjacent, opposite)
        marker_size = min(adjacent, opposite) * 0.15

        #Draw right-angle marker
        ax.plot(
            [
                adjacent - marker_size,
                adjacent - marker_size,
                adjacent
            ],
            [0, marker_size, marker_size],
            color="white",
            linewidth=1.2
        )

        #Draw reference angle arc
        arc_radius = min(adjacent, opposite) * 0.4

        arc_angles = np.linspace(
            0, math.radians(angle), 100
        )

        ax.plot(
            arc_radius * np.cos(arc_angles),
            arc_radius * np.sin(arc_angles),
            color="white",
            linewidth=1.5
        )

        #Reference angle label
        ax.annotate(
            f"{angle:.0f}°",
            (0, 0),
            xytext=(-8, 8),
            textcoords="offset points",
            color="white",
            ha="right",
            fontsize=11
        )

        #Complementary angle label
        ax.annotate(
            f"{other_angle:.0f}°",
            (adjacent, opposite),
            xytext=(8, 8),
            textcoords="offset points",
            color="white",
            fontsize=11
        )

        #Adjacent side label
        ax.annotate(
            f"Adjacent: {adjacent:.2f}",
            (adjacent / 2, 0),
            xytext=(0, -18),
            textcoords="offset points",
            color="#60A5FA",
            ha="center",
            fontsize=11
        )

        #Opposite side label
        ax.annotate(
            f"Opposite: {opposite:.2f}",
            (adjacent, opposite / 2),
            xytext=(12, 0),
            textcoords="offset points",
            color="#34D399",
            va="center",
            fontsize=11
        )

        #Hypotenuse label
        ax.annotate(
            f"Hypotenuse: {hypotenuse:.2f}",
            (adjacent / 2, opposite / 2),
            xytext=(-12, 12),
            textcoords="offset points",
            color="#FBBF24",
            ha="right",
            fontsize=11
        )

        #Set graph boundaries with extra room for labels
        ax.set_xlim(
            -size * 0.45,
            adjacent + size * 0.45
        )

        ax.set_ylim(
            -size * 0.2,
            opposite + size * 0.2
        )

        #Update control labels
        angle_label.configure(
            text=f"Reference Angle: {angle:.0f}°"
        )

        length_label.configure(
            text=f"Known Side Length: {length:.1f}"
        )

        #Update result cards
        result_labels["Adjacent"].configure(
            text=f"{adjacent:.3f}"
        )

        result_labels["Opposite"].configure(
            text=f"{opposite:.3f}"
        )

        result_labels["Hypotenuse"].configure(
            text=f"{hypotenuse:.3f}"
        )

        result_labels["Area"].configure(
            text=f"{area:.3f}"
        )

        result_labels["Perimeter"].configure(
            text=f"{perimeter:.3f}"
        )

        result_labels["Other Angle"].configure(
            text=f"{other_angle:.0f}°"
        )

        #Refresh visualization
        canvas.draw_idle()

    #Reset triangle parameters
    def reset_triangle():

        angle_slider.set(35)
        length_slider.set(10)
        side_selector.set("hypotenuse")

        update_triangle()

    ctk.CTkButton(
        parent,
        text="Reset Triangle",
        command=reset_triangle,
        width=180
    ).pack(pady=(5, 10))

    #Display initial triangle
    update_triangle()