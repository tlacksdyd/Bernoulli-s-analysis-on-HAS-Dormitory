import sympy as sp

# Define the variables and constants
h, A, a, V = sp.symbols('h A a V')
g = 9.8  # Gravity constant

# Define the equation
equation = sp.Eq(2 * g * h, ((1 - a**2/A**2) * V**2) - ((a**2/A**2) * h * sp.diff(V**2, h)))

# Function to solve for V
def solve_for_V(h_value, A_value, a_value):
    # Substitute the given values into the equation
    equation_subs = equation.subs({h: h_value, A: A_value, a: a_value})
    
    # Use numerical solver to find V
    solution = sp.solve(equation_subs, V)
    
    return solution

# User input
h_value = float(input("Enter the height of the tank (h): "))
A_value = float(input("Enter the bottom area of the tank (A): "))
a_value = float(input("Enter the area of the hole (a): "))

# Find the value of V
solutions = solve_for_V(h_value, A_value, a_value)

if solutions:
    for sol in solutions:
        if sol.is_real:
            print(f"The velocity of the water (V) is approximately {sol:.2f} m/s")
else:
    print("No real solutions found for V.")
