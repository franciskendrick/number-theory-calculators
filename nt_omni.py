import math


def run_single_euclidean(a: int, b: int, show_steps: bool = True) -> tuple[int, list, int, int]:
    """Runs Euclidean algorithm and backward substitution for two numbers."""
    abs_a, abs_b = max(abs(a), abs(b)), min(abs(a), abs(b))
    
    steps = []
    temp_a, temp_b = abs_a, abs_b
    while temp_b != 0:
        q = temp_a // temp_b
        r = temp_a % temp_b
        steps.append((temp_a, temp_b, q, r))
        temp_a, temp_b = temp_b, r

    if len(steps) == 1 and steps[0][3] == 0:
        gcd_val = abs_b
    else:
        gcd_val = steps[-2][3]

    if show_steps:
        for step_a, step_b, q, r in steps:
            print(f"{step_a} = {q}({step_b}) + {r}")

    # Backward substitution for Bézout coefficients
    nz_steps = [s for s in steps if s[3] != 0]
    if not nz_steps:
        x_final, y_final = 0, 1
    else:
        last_step = nz_steps[-1]
        terms = [[1, last_step[0]], [-last_step[2], last_step[1]]]

        for i in range(len(nz_steps) - 2, -1, -1):
            sub_step = nz_steps[i]
            sub_val, sub_a, sub_b, sub_q = sub_step[3], sub_step[0], sub_step[1], sub_step[2]

            expanded_terms = []
            for c, v in terms:
                if v == sub_val:
                    expanded_terms.append([c, sub_a])
                    expanded_terms.append([-c * sub_q, sub_b])
                else:
                    expanded_terms.append([c, v])

            combined_dict = {}
            for c, v in expanded_terms:
                combined_dict[v] = combined_dict.get(v, 0) + c

            terms = [[c, v] for v, c in combined_dict.items() if c != 0]

        x_final = sum(c for c, v in terms if v == abs_a)
        y_final = sum(c for c, v in terms if v == abs_b)

    if abs(a) < abs(b):
        x_final, y_final = y_final, x_final

    return gcd_val, steps, x_final, y_final


def solve_diophantine(a: int, b: int, c: int) -> None:
    """Provides full step-by-step solution for linear Diophantine equations ax + by = c."""
    print(f"\nax + by = c")
    print(f"Given equation: {a}x + {b}y = {c}\n")

    # STEP 1: Find the GCD
    print("STEP 1: Find the GCD")
    abs_a, abs_b = abs(a), abs(b)
    gcd_val, steps, _, _ = run_single_euclidean(abs_a, abs_b, show_steps=True)
    print(f"({abs_a}, {abs_b}) = {gcd_val}\n")

    # STEP 2: Check if GCD (d) | c
    print("STEP 2: Check if GCD (d) | c")
    if c % gcd_val != 0:
        print(f"{gcd_val} does not divide {c} ({c} / {gcd_val} = {c / gcd_val:.2f})")
        print("Therefore, there is NO integer solution.\n")
        return
    else:
        quotient = c // gcd_val
        print(f"{gcd_val}|{c} = {c}/{gcd_val} = {quotient}")
        print("Therefore, there is an integer solution\n")

    # STEP 3: Simplify
    print("STEP 3: Simplify")
    print(f"({a}x + {b}y)/{gcd_val} = {c}/{gcd_val}")
    a_prime = a // gcd_val
    b_prime = b // gcd_val
    c_prime = c // gcd_val
    print(f"{a_prime}x + {b_prime}y = {c_prime}\n")

    # STEP 4: GCD of Simplified Given
    print("STEP 4: GCD of Simplified Given")
    s_gcd, s_steps, x_prime, y_prime = run_single_euclidean(abs(a_prime), abs(b_prime), show_steps=True)
    print(f"({abs(a_prime)}, {abs(b_prime)}) = {s_gcd}\n")

    # STEP 5: Backward Substitution / Particular Solution base
    print("Step 5: Simplify & Back-Substitute")
    nz_steps = [s for s in s_steps if s[3] != 0]
    if not nz_steps:
        bx, by = 0, 1
    else:
        last_step = nz_steps[-1]
        terms = [[1, last_step[0]], [-last_step[2], last_step[1]]]
        
        def format_terms(t_list):
            parts = []
            for idx, (coeff, val) in enumerate(t_list):
                if coeff == 0:
                    continue
                if idx == 0:
                    part = f"{val}" if coeff == 1 else (f"-{val}" if coeff == -1 else f"{coeff}({val})")
                else:
                    sign = "+" if coeff > 0 else "-"
                    abs_c = abs(coeff)
                    part = f"{sign} {val}" if abs_c == 1 else f"{sign} {abs_c}({val})"
                parts.append(part)
            return " ".join(parts)

        print(f"{s_gcd} = {format_terms(terms)}")

        for i in range(len(nz_steps) - 2, -1, -1):
            sub_step = nz_steps[i]
            sub_val, sub_a, sub_b, sub_q = sub_step[3], sub_step[0], sub_step[1], sub_step[2]
            
            expanded_terms = []
            for coeff, val in terms:
                if val == sub_val:
                    expanded_terms.append([coeff, sub_a])
                    expanded_terms.append([-coeff * sub_q, sub_b])
                else:
                    expanded_terms.append([coeff, val])
            
            combined_dict = {}
            for coeff, val in expanded_terms:
                combined_dict[val] = combined_dict.get(val, 0) + coeff
            terms = [[coeff, val] for val, coeff in combined_dict.items() if coeff != 0]
            print(f"{s_gcd} = {format_terms(terms)}")

    # Correct signs relative to original a_prime, b_prime positions
    bx, by = x_prime, y_prime
    if abs(a_prime) < abs(b_prime):
        bx, by = by, bx
        
    print(f"1 = {abs(a_prime)}({bx}) + {abs(b_prime)}({by})")
    # Adjust signs if needed for a_prime * x + b_prime * y = 1
    if a_prime < 0: bx = -bx
    if b_prime < 0: by = -by
    print(f"1 = {a_prime}({bx}) + {b_prime}({by})\n")

    # STEP 6: Multiply to c_prime
    print(f"Step 6: Multiply to {c_prime}")
    x0 = bx * c_prime
    y0 = by * c_prime
    print(f"{c_prime} = {c_prime}({a_prime}({bx}) + {b_prime}({by}))")
    print(f"{c_prime} = {a_prime}({x0}) + {b_prime}({y0})\n")

    print("Thus we have a particular solution")
    print(f"x0 = {x0}, y0 = {y0}\n")

    # General Solution
    print("General Solution:")
    step_bx = abs(b_prime)
    step_ay = abs(a_prime)
    print(f"x = {x0} + {step_bx}t")
    print(f"y = {y0} - {step_ay}t  (where t is an integer)")


def solve_number_theory(numbers: list[int]) -> None:
    n = len(numbers)
    if n == 3:
        solve_diophantine(numbers[0], numbers[1], numbers[2])
        return

    # Standard 2 or more numbers GCD/LCM handling...
    print("\nGCD Solution:")
    final_gcd = math.gcd(*numbers)
    print(f"Therefore, GCD({', '.join(map(str, numbers))}) = {final_gcd}\n")


def run_omni(numbers: list[int]) -> None:
    if len(numbers) < 2:
        print("Error: Please provide at least two numbers.")
        return
    solve_number_theory(numbers)


if __name__ == "__main__":
    user_input = input("Input your Numbers (e.g., 15 10 100): ")
    try:
        nums = [int(n.strip()) for n in user_input.split()]
        run_omni(nums)
    except ValueError:
        print("Error: Invalid input. Please enter space-separated integers.")