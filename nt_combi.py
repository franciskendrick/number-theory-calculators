import math
from sympy import symbols
from sympy.solvers.diophantine import diophantine


def linear_combination_gcd(a: int, b: int) -> tuple[int, int, int]:
    """
    Recursive Extended Euclidean Algorithm.
    Returns (gcd, x, y) satisfying Bézout's identity: gcd = a(x) + b(y).
    """
    if b == 0:
        return a, 1, 0
    
    gcd_val, x1, y1 = linear_combination_gcd(b, a % b)
    x = y1
    y = x1 - (a // b) * y1
    return gcd_val, x, y


def run_combi(numbers: list[int]) -> None:
    """Calculates GCD, LCM, Linear Combination (2 nums), or Diophantine Equation (3 nums) using SymPy."""
    if len(numbers) < 2:
        print("Error: Please provide at least two numbers.")
        return

    if len(numbers) == 2:
        a, b = numbers[0], numbers[1]
        gcd_val, x, y = linear_combination_gcd(a, b)
        
        if gcd_val < 0:
            gcd_val, x, y = -gcd_val, -x, -y
            
        lcm_val = abs(a * b) // gcd_val if gcd_val != 0 else 0

        print(f"\nThe GCD is: {gcd_val}")
        print(f"The LCM is: {lcm_val}")
        print("\nLinear Combination:")
        print(f"({a}, {b}) = {a}({x}) + {b}({y})")
        
    elif len(numbers) == 3:
        a, b, c = numbers[0], numbers[1], numbers[2]
        print(f"\n--- Running Diophantine Solver for {a}x + {b}y = {c} ---")
        
        x, y = symbols('x y', integer=True)
        eq = a * x + b * y - c
        solutions = diophantine(eq, syms=(x, y))
        
        gcd_val = math.gcd(a, b)
        lcm_val = math.lcm(a, b)
        
        print(f"GCD of coefficients ({a}, {b}): {gcd_val}")
        print(f"LCM of coefficients: {lcm_val}")
        
        if c % gcd_val != 0:
            print(f"Divisibility Check: {gcd_val} does not divide {c}. No integer solutions exist.")
        else:
            print(f"General Solution Set: {solutions}")
            
    else:
        gcd_val = math.gcd(*numbers)
        lcm_val = math.lcm(*numbers)
        print(f"\nThe GCD is: {gcd_val}")
        print(f"The LCM is: {lcm_val}")
        print("\n[Note: Combi evaluation formatting is optimized for 2 or 3 numbers.]")


if __name__ == "__main__":
    user_input = input("Input your Numbers: ")
    try:
        nums = [int(n.strip()) for n in user_input.split()]
        run_combi(nums)
    except ValueError:
        print("Error: Invalid input. Please enter space-separated integers.")