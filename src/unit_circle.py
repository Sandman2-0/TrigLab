import math
import customtkinter as ctk
import numpy as np
from matplotlib.figure import Figure
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg

def calculate_trig(angle):
    radians = math.radians(angle) #Convert given angle from degrees to radians

    sine = math.sin(radians)
    cosine = math.cos(radians)

    if abs(cosine)<1e-10:   #Check if tangent is undefined
                            #Treating cosine values that are close to zero as zero
                            #^accounts for floating-point precision errors
        tangent = None
    else:
        tangent = sine/cosine

    return sine, cosine, tangent

def show_unit_circle(parent):

    #Page heading
    title = ctk.CTkLabel(
        parent,
        text="Unit Circle",
        font=("Arial", 28, "bold")
    )
    title.pack(pady=(15, 5))

    description = ctk.CTkLabel(
        parent,
        text="Explore the relationship between angles and trigonometric functions.",
        text_color="#A0A0A0"
    )
    description.pack(pady=(0, 10))

    #Create the Matplotlib figure
    figure = Figure(figsize=(6, 3), dpi=100)
    figure.patch.set_facecolor("#202020")

    ax = figure.add_subplot(111)

    canvas = FigureCanvasTkAgg(figure, master=parent)
    canvas.get_tk_widget().configure(
        bg="#202020",
        highlightthickness=0
    )
    canvas.get_tk_widget().pack(
        side="top",
        fill="both",
        expand=True,
        padx=20,
        pady=5
    )

    #Angle display
    angle_label = ctk.CTkLabel(
        parent,
        text="Angle: 45°",
        font=("Arial", 20, "bold")
    )
    angle_label.pack(pady=5)

    #Trigonometric results
    results = ctk.CTkFrame(parent, fg_color="transparent")
    results.pack(fill="x", padx=20, pady=5)

    result_labels = {}

    colours = {
        "Sine": "#34D399",
        "Cosine": "#60A5FA",
        "Tangent": "#FBBF24"
    }

    for name, colour in colours.items():

        card = ctk.CTkFrame(results, corner_radius=10)
        card.pack(side="left", expand=True, fill="x", padx=5)

        ctk.CTkLabel(
            card,
            text=name,
            text_color=colour,
            font=("Arial", 14, "bold")
        ).pack(pady=(8, 0))

        value_label = ctk.CTkLabel(
            card,
            text="0.0000",
            font=("Arial", 22, "bold")
        )
        value_label.pack(pady=(0, 8))

        result_labels[name] = value_label

    #Radians display
    radians_label = ctk.CTkLabel(parent, text="")
    radians_label.pack(pady=3)

    #Generate coordinates for the circle
    circle_angles = np.linspace(0, 2 * math.pi, 360)
    circle_x = np.cos(circle_angles)
    circle_y = np.sin(circle_angles)

    #Format numerical results
    def format_value(value):
        if value is None:
            return "Undefined"

        if abs(value) < 1e-10:
            value = 0

        return f"{value:.4f}"

    #Update the visualization
    def update_circle(value):

        angle = float(value)

        #Call your mathematical backend
        sine, cosine, tangent = calculate_trig(angle)

        #Clear the previous drawing
        ax.clear()

        #Configure graph appearance
        ax.set_facecolor("#202020")
        ax.set_aspect("equal")
        ax.set_xlim(-1.3, 1.3)
        ax.set_ylim(-1.3, 1.3)

        ax.tick_params(colors="#A0A0A0")

        for spine in ax.spines.values():
            spine.set_visible(False)

        ax.grid(True, color="#383838", alpha=0.6)

        #Draw coordinate axes
        ax.axhline(0, color="#808080", linewidth=1)
        ax.axvline(0, color="#808080", linewidth=1)

        #Draw the unit circle
        ax.plot(
            circle_x,
            circle_y,
            color="#A0A0A0",
            linewidth=1.5
        )

        #Draw cosine (horizontal component)
        ax.plot(
            [0, cosine],
            [0, 0],
            color="#60A5FA",
            linewidth=3,
            label="Cosine"
        )

        #Draw sine (vertical component)
        ax.plot(
            [cosine, cosine],
            [0, sine],
            color="#34D399",
            linewidth=3,
            label="Sine"
        )

        #Draw the radius
        ax.plot(
            [0, cosine],
            [0, sine],
            color="#FBBF24",
            linewidth=2
        )

        #Draw the point on the circle
        ax.scatter(
            cosine,
            sine,
            color="#FBBF24",
            s=60,
            zorder=5
        )

        #Draw the angle arc
        arc_angles = np.linspace(
            0, math.radians(angle), 100
        )

        ax.plot(
            0.2 * np.cos(arc_angles),
            0.2 * np.sin(arc_angles),
            color="#FBBF24",
            linewidth=1.5
        )

        #Display coordinates beside the point
        ax.annotate(
            f"({format_value(cosine)}, {format_value(sine)})",
            (cosine, sine),
            xytext=(0, 12),
            textcoords="offset points",
            color="white",
            ha="center",
            fontsize=9
        )

        #Update displayed values
        angle_label.configure(text=f"Angle: {angle:.0f}°")

        radians_label.configure(
            text=f"Radians: {math.radians(angle):.4f}"
        )

        result_labels["Sine"].configure(
            text=format_value(sine)
        )

        result_labels["Cosine"].configure(
            text=format_value(cosine)
        )

        result_labels["Tangent"].configure(
            text=format_value(tangent)
        )

        #Refresh the Matplotlib canvas
        canvas.draw_idle()

    #Angle slider
    slider = ctk.CTkSlider(
        parent,
        from_=0,
        to=360,
        number_of_steps=360,
        command=update_circle
    )
    slider.pack(fill="x", padx=40, pady=10)

    #Set an angle using a preset button
    def set_angle(angle):
        slider.set(angle)
        update_circle(angle)

    #Common angle presets
    presets = ctk.CTkFrame(parent, fg_color="transparent")
    presets.pack(pady=(5, 15))

    for angle in [0, 30, 45, 60, 90, 180, 270, 360]:

        ctk.CTkButton(
            presets,
            text=f"{angle}°",
            width=48,
            command=lambda a=angle: set_angle(a)
        ).pack(side="left", padx=3)

    #Initial angle
    set_angle(45)