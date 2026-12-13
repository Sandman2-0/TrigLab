import math
import customtkinter as ctk

def show_converter(parent):
    #Page heading
    ctk.CTkLabel(
        parent,
        text="Angle Converter",
        font=("Arial", 28, "bold")
    ).pack(pady=(15, 5))

    ctk.CTkLabel(
        parent,
        text="Convert between degrees and radians.",
        text_color="#A0A0A0"
    ).pack(pady=(0, 20))

    #Main converter container
    container = ctk.CTkFrame(parent, corner_radius=15)
    container.pack(padx=40, pady=10, fill="x")

    #Conversion direction selector
    mode_selector = ctk.CTkSegmentedButton(
        container,
        values=[
            "Degrees to Radians",
            "Radians to Degrees"
        ],
        command=lambda value: update_conversion()
    )
    mode_selector.set("Degrees to Radians")
    mode_selector.pack(pady=20)

    #Input label
    input_label = ctk.CTkLabel(
        container,
        text="Enter angle in degrees",
        font=("Arial", 16, "bold")
    )
    input_label.pack(pady=5)

    #Angle input field
    angle_entry = ctk.CTkEntry(
        container,
        placeholder_text="Enter angle",
        font=("Arial", 22),
        height=50,
        justify="center"
    )
    angle_entry.pack(fill="x", padx=40, pady=10)

    ctk.CTkLabel(
        container,
        text="↓",
        font=("Arial", 30),
        text_color="#A0A0A0"
    ).pack(pady=5)

    #Result card
    result_card = ctk.CTkFrame(
        container,
        fg_color="#191919",
        corner_radius=10
    )
    result_card.pack(fill="x", padx=40, pady=10)

    ctk.CTkLabel(
        result_card,
        text="Converted Angle",
        text_color="#A0A0A0",
        font=("Arial", 14)
    ).pack(pady=(15, 5))

    result_label = ctk.CTkLabel(
        result_card,
        text="",
        text_color="#60A5FA",
        font=("Arial", 32, "bold"),
        wraplength=500
    )
    result_label.pack(pady=(0, 15))

    #Update the conversion result
    def update_conversion(event=None):

        mode = mode_selector.get()

        if mode == "Degrees to Radians":
            input_label.configure(
                text="Enter angle in degrees"
            )
            unit = " rad"

        else:
            input_label.configure(
                text="Enter angle in radians"
            )
            unit = "°"

        try:
            angle = float(angle_entry.get())

            if not math.isfinite(angle):
                raise ValueError("Invalid angle")

            if mode == "Degrees to Radians":
                result = math.radians(angle) #Converting from degrees to radians
            else:
                result = math.degrees(angle) #Converting from radians to degrees

            result_label.configure(
                text=f"{result:.6f}{unit}",
                text_color="#60A5FA"
            )

        except ValueError:

            if angle_entry.get().strip() == "":
                result_label.configure(
                    text="—",
                    text_color="#A0A0A0"
                )
            else:
                result_label.configure(
                    text="Invalid input",
                    text_color="#EF4444"
                )

    #Clear the input field
    def clear_input():
        angle_entry.delete(0, "end")
        update_conversion()

    ctk.CTkButton(
        container,
        text="Clear",
        command=clear_input,
        width=150
    ).pack(pady=(5, 20))

    #Conversion formulas
    formula_frame = ctk.CTkFrame(
        parent,
        corner_radius=10
    )
    formula_frame.pack(fill="x", padx=40, pady=15)

    ctk.CTkLabel(
        formula_frame,
        text="Conversion Formulas",
        font=("Arial", 18, "bold")
    ).pack(pady=(15, 10))

    ctk.CTkLabel(
        formula_frame,
        text="Radians = Degrees × π / 180",
        font=("Arial", 16)
    ).pack(pady=5)

    ctk.CTkLabel(
        formula_frame,
        text="Degrees = Radians × 180 / π",
        font=("Arial", 16)
    ).pack(pady=(5, 15))

    #Update whenever the user types
    angle_entry.bind("<KeyRelease>", update_conversion)

    #Default input
    angle_entry.insert(0, "180")
    update_conversion()