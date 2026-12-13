# TrigLab

**CISC 121 Final Project**

**Demonstration video:** [Download](https://github.com/Sandman2-0/TrigLab/blob/0175999c06268f894b36429a15d7cc486be9a2c9/TrigLab_Demo.mp4)

https://github.com/user-attachments/assets/08f3e7f0-a351-4160-add4-6b8f5164e31c

## Project Description

TrigLab is an interactive trigonometry and geometry simulator developed in Python. Its purpose is to help students understand mathematical concepts through interactive visualizations rather than relying solely on static diagrams and formulas.

The application features four interactive tools accessible through a dark-themed graphical user interface with sidebar navigation. Users can adjust mathematical parameters and immediately observe how their changes affect visualizations and calculated results.

## Features

### Interactive Unit Circle
- Adjust the angle from 0° to 360° using a slider or common-angle presets.
- View real-time sine, cosine, tangent and radian values.
- Display tangent as undefined at angles where cosine is effectively zero.

### Trigonometric Graph Visualizer
- Explore sine, cosine and tangent graphs.
- Adjust vertical scaling, frequency factor, phase shift and vertical shift using sliders.
- View the updated equation, amplitude, period and midline.
- Visualize tangent discontinuities.

### Right Triangle Calculator
- Adjust a reference angle and select a known side (adjacent, opposite or hypotenuse).
- Change the known side length and calculate the remaining sides.
- View a dynamically generated, colour-coded triangle.
- Calculate the area, perimeter and complementary angle.

### Angle Converter
- Convert degrees to radians and radians to degrees.
- View results automatically as values are entered.
- Display conversion formulas

## Technologies Used

- **Python 3:** Mathematical calculations, application logic and input validation.
- **CustomTkinter:** Graphical user interface, navigation and interactive controls.
- **Matplotlib:** Dynamic mathematical graphs and geometric visualizations.
- **NumPy:** Generation of numerical coordinates for visualizations.
- **math:** Python's built-in mathematical library for trigonometric calculations and angle conversions.

## Installation

1. Ensure Python 3 is installed on your computer.
2. Download or clone this GitHub repository.
3. Open a terminal in the TrigLab project directory.
4. Install the required dependencies:

   ```bash
   python -m pip install -r requirements.txt
   ```

## Running the Application

From the project directory, run:

```bash
python main.py
```

The application will open in a desktop window. Use the sidebar to navigate between the four features. Adjust the sliders, buttons and input fields to explore each mathematical concept.

## Project Structure

```text
TrigLab/
├── src/
│   ├── main.py             #Main window and sidebar navigation
│   ├── unit_circle.py      #Unit circle calculations and visualization
│   ├── trig_graphs.py      #Trigonometric graphs and properties
│   ├── right_triangle.py   #Right triangle calculations and visualization
│   └── converter.py        #Degrees and radians converter
├── README.md               #Project documentation
├── requirements.txt        #External Python dependencies
└── TrigLab_Demo.mp4        #Application demonstration video
```

## Lessons Learned

- **Modular programming:** Through this project, I learned how to organize a larger Python application into separate modules. Separating each feature into its own file made the code easier to navigate, maintain and debug.
- **Floating-point precision:** I learned that mathematical calculations in Python do not always produce exact results due to floating-point precision limitations. For example, the cosine of 90° may be represented by a very small nonzero number instead of zero. Using a small tolerance allowed the application to identify undefined tangent values and display them appropriately.

## Opportunities for Improvement

- **Non-right triangles:** Extend the triangle calculator to support non-right triangles using the sine and cosine laws.
- **Custom equations:** Allow users to enter their own trigonometric equations rather than being limited to the existing function selections and parameters.
- **Interactive practice questions:** Introduce exercises that allow students to test their understanding of trigonometry and receive immediate feedback.

## Wins

- Successfully connecting mathematical calculations to interactive visualizations was a major achievement, as it allowed users to immediately see the effects of changing mathematical parameters.
- I am also proud of how the application handles mathematical edge cases, such as undefined tangent values and discontinuities in tangent graphs.
- Most importantly, I created an application that could genuinely help students understand trigonometry by allowing them to experiment with mathematical concepts visually.

## AI Usage and Acknowledgements

ChatGPT was used during the development of TrigLab. It assisted with project planning, GUI implementation using CustomTkinter, Matplotlib visualizations and documentation.

My contributions included selecting the project concept and features, participating in the development and integration of the mathematical backend, and implementing/testing the application locally.

**AI conversation references:**
- [TrigLab development conversation](https://chatgpt.com/share/6b1e0fdd-d070-83ea-b0d3-68f1616ae6fb)
