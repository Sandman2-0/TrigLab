import math
import customtkinter as ctk
import numpy as np
from matplotlib.figure import Figure
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg

def calculate_graph(function, x_values, A, B, C, D):
    y_values = []

    for x in x_values:
        angle = B*(x-C)

        if function == "sin":
            y = A*math.sin(angle)+D

        elif function == "cos":
            y = A*math.cos(angle)+D

        elif function == "tan":
            #Check if tangent is undefined
            if abs(math.cos(angle)) < 1e-10:
                y = float("nan")
            else:
                y = A*math.tan(angle) + D

        else:
            raise ValueError("Invalid trigonometric function")

        y_values.append(y)

    return y_values

def calculate_properties(function, A, B, D):
    if function == "tan":
        amplitude = None
        period = math.pi/abs(B)

    else:
        amplitude = abs(A)
        period = (2 * math.pi)/abs(B)

    midline = D

    return amplitude, period, midline

def show_trig_graphs(parent):
    #Page heading
    ctk.CTkLabel(
        parent,
        text="Trigonometric Graphs",
        font=("Arial", 28, "bold")
    ).pack(pady=(15, 5))

    ctk.CTkLabel(
        parent,
        text="Explore transformations of trigonometric functions.",
        text_color="#A0A0A0"
    ).pack(pady=(0, 10))

    #Function selection
    function_selector = ctk.CTkSegmentedButton(
        parent,
        values=["sin", "cos", "tan"],
        command=lambda value: update_graph()
    )
    function_selector.pack(pady=5)
    function_selector.set("sin")

    #Equation display
    equation_label = ctk.CTkLabel(
        parent,
        text="",
        font=("Arial", 20, "bold")
    )
    equation_label.pack(pady=5)

    #Matplotlib figure
    figure = Figure(figsize=(6, 3), dpi=100)
    figure.patch.set_facecolor("#202020")

    ax = figure.add_subplot(111)

    figure.subplots_adjust(
        left=0.08,
        right=0.97,
        top=0.95,
        bottom=0.15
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

    #Parameter controls
    controls = ctk.CTkFrame(parent, fg_color="transparent")
    controls.pack(fill="x", padx=20, pady=5)

    controls.grid_columnconfigure(0, weight=1)
    controls.grid_columnconfigure(1, weight=1)

    sliders = {}
    parameter_labels = {}

    #Name, description, minimum, maximum, default, steps
    parameters = [
        ("A", "Amplitude / Scale", 0.5, 5, 1, 45),
        ("B", "Frequency Factor", 0.5, 5, 1, 45),
        ("C", "Phase Shift (rad)", -math.pi, math.pi, 0, 200),
        ("D", "Vertical Shift", -5, 5, 0, 100)
    ]

    for i, parameter in enumerate(parameters):

        name, description, minimum, maximum, default, steps = parameter

        frame = ctk.CTkFrame(controls)

        frame.grid(
            row=i // 2,
            column=i % 2,
            sticky="ew",
            padx=5,
            pady=5
        )

        label = ctk.CTkLabel(
            frame,
            text=f"{description}: {default:.2f}",
            font=("Arial", 13, "bold")
        )
        label.pack(pady=(5, 0))

        slider = ctk.CTkSlider(
            frame,
            from_=minimum,
            to=maximum,
            number_of_steps=steps,
            command=lambda value: update_graph()
        )

        slider.set(default)
        slider.pack(fill="x", padx=15, pady=(5, 10))

        sliders[name] = slider
        parameter_labels[name] = label

    #Graph property cards
    properties = ctk.CTkFrame(
        parent,
        fg_color="transparent"
    )
    properties.pack(fill="x", padx=20, pady=5)

    property_labels = {}

    for name in ["Amplitude", "Period", "Midline"]:

        card = ctk.CTkFrame(properties)

        card.pack(
            side="left",
            expand=True,
            fill="x",
            padx=5
        )

        ctk.CTkLabel(
            card,
            text=name,
            text_color="#A0A0A0",
            font=("Arial", 13, "bold")
        ).pack(pady=(5, 0))

        label = ctk.CTkLabel(
            card,
            text="",
            font=("Arial", 20, "bold")
        )
        label.pack(pady=(0, 5))

        property_labels[name] = label

    #Generate x coordinates from -2pi to 2pi
    x_values = np.linspace(
        -2 * math.pi,
        2 * math.pi,
        2000
    )

    colours = {
        "sin": "#34D399",
        "cos": "#60A5FA",
        "tan": "#FBBF24"
    }

    #Update the graph and displayed properties
    def update_graph():
        function = function_selector.get()

        A = sliders["A"].get()
        B = sliders["B"].get()
        C = sliders["C"].get()
        D = sliders["D"].get()

        #Call mathematical backend
        y_values = calculate_graph(
            function, x_values, A, B, C, D
        )

        amplitude, period, midline = calculate_properties(
            function, A, B, D
        )

        #Prevent lines from crossing tangent asymptotes
        if function == "tan":

            for i in range(1, len(x_values)):

                previous_angle = B * (x_values[i - 1] - C)
                current_angle = B * (x_values[i] - C)

                previous_interval = math.floor(
                    (previous_angle + math.pi / 2) / math.pi
                )

                current_interval = math.floor(
                    (current_angle + math.pi / 2) / math.pi
                )

                if previous_interval != current_interval:
                    y_values[i] = float("nan")

        #Clear the previous graph
        ax.clear()

        #Configure graph appearance
        ax.set_facecolor("#202020")
        ax.tick_params(colors="#A0A0A0")

        for spine in ax.spines.values():
            spine.set_visible(False)

        ax.grid(True, color="#383838", alpha=0.6)

        #Coordinate axes
        ax.axhline(0, color="#808080", linewidth=1)
        ax.axvline(0, color="#808080", linewidth=1)

        #Draw the midline
        ax.axhline(
            midline,
            color="#A0A0A0",
            linestyle="--",
            linewidth=1,
            alpha=0.7
        )

        #Plot the selected function
        ax.plot(
            x_values,
            y_values,
            color=colours[function],
            linewidth=2
        )

        ax.set_xlim(-2 * math.pi, 2 * math.pi)

        #Set appropriate vertical boundaries
        if function == "tan":
            ax.set_ylim(D - 10, D + 10)
        else:
            limit = max(2, abs(D) + abs(A) + 1)
            ax.set_ylim(-limit, limit)

        #Label the x-axis using multiples of pi
        ax.set_xticks([
            -2*math.pi,
            -3*math.pi/ 2,
            -math.pi,
            -math.pi/2,
            0,
            math.pi/2,
            math.pi,
            3*math.pi/2,
            2*math.pi
        ])

        ax.set_xticklabels([
            "-2π", "-3π/2", "-π", "-π/2",
            "0",
            "π/2", "π", "3π/2", "2π"
        ])

        ax.set_xlabel("Radians", color="#A0A0A0")

        #Update equation
        equation_label.configure(
            text=(
                f"y = {A:.2f} {function}"
                f"({B:.2f}(x {-C:+.2f})) {D:+.2f}"
            ),
            text_color=colours[function]
        )

        #Update parameter labels
        for parameter in parameters:

            name = parameter[0]
            description = parameter[1]
            value = sliders[name].get()

            parameter_labels[name].configure(
                text=f"{description}: {value:.2f}"
            )

        #Update graph properties
        if amplitude is None:
            amplitude_text = "N/A"
        else:
            amplitude_text = f"{amplitude:.2f}"

        property_labels["Amplitude"].configure(
            text=amplitude_text
        )

        property_labels["Period"].configure(
            text=f"{period:.3f} rad"
        )

        property_labels["Midline"].configure(
            text=f"y = {midline:.2f}"
        )

        canvas.draw_idle()

    #Reset all parameters
    def reset_parameters():

        sliders["A"].set(1)
        sliders["B"].set(1)
        sliders["C"].set(0)
        sliders["D"].set(0)

        update_graph()

    ctk.CTkButton(
        parent,
        text="Reset Parameters",
        command=reset_parameters,
        width=180
    ).pack(pady=(5, 10))

    #Display the initial graph
    update_graph()