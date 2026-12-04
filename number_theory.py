"""Core number theory algorithms with optional step-by-step derivations."""

from dataclasses import dataclass
import math
from typing import List, Optional, Tuple


@dataclass
class DivisionStep:
    dividend: int
    divisor: int
    quotient: int
    remainder: int


@dataclass
class GCDResult:
    inputs: List[int]
    gcd: int
    steps: List[Tuple[int, int, List[DivisionStep]]]


@dataclass
class LCMResult:
    inputs: List[int]
    lcm: int
    steps: List[Tuple[int, int, int, int]]  # (a, b, gcd(a,b), lcm(a,b))


@dataclass
class BezoutResult:
    a: int
    b: int
    gcd: int
    x: int
    y: int
    division_steps: List[DivisionStep]
    substitution_steps: List[str]


@dataclass
class DiophantineResult:
    a: int
    b: int
    c: int
    gcd: int
    has_solution: bool
    x0: Optional[int] = None
    y0: Optional[int] = None
    step_x: Optional[int] = None
    step_y: Optional[int] = None
    bezout: Optional[BezoutResult] = None


def _euclidean_steps(a: int, b: int) -> Tuple[int, List[DivisionStep]]:
    """Compute gcd(|a|, |b|) and record division steps."""
    x, y = abs(a), abs(b)
    steps: List[DivisionStep] = []
    if x == 0 and y == 0:
        return 0, steps
    while y != 0:
        q, r = divmod(x, y)
        steps.append(DivisionStep(dividend=x, divisor=y, quotient=q, remainder=r))
        x, y = y, r
    return x, steps


def compute_gcd(numbers: List[int], include_steps: bool = True) -> GCDResult:
    """Compute GCD of two or more integers with optional pairwise division steps."""
    if len(numbers) < 2:
        raise ValueError("At least two integers are required.")

    current = abs(numbers[0])
    all_steps: List[Tuple[int, int, List[DivisionStep]]] = []

    for nxt in numbers[1:]:
        g, div_steps = _euclidean_steps(current, nxt)
        if include_steps:
            all_steps.append((current, abs(nxt), div_steps))
        current = g

    return GCDResult(inputs=numbers, gcd=current, steps=all_steps)


def compute_lcm(numbers: List[int], include_steps: bool = True) -> LCMResult:
    """Compute LCM of two or more integers with optional pairwise reduction steps."""
    if len(numbers) < 2:
        raise ValueError("At least two integers are required.")

    current = abs(numbers[0])
    steps: List[Tuple[int, int, int, int]] = []

    for nxt in numbers[1:]:
        b = abs(nxt)
        if current == 0 or b == 0:
            g = math.gcd(current, b)
            new_lcm = 0
        else:
            g = math.gcd(current, b)
            new_lcm = (current * b) // g
        if include_steps:
            steps.append((current, b, g, new_lcm))
        current = new_lcm

    return LCMResult(inputs=numbers, lcm=current, steps=steps)


def compute_bezout(a: int, b: int, include_steps: bool = True) -> BezoutResult:
    """Compute Extended Euclidean Algorithm: gcd(a, b) = a*x + b*y."""
    if a == 0 and b == 0:
        raise ValueError("Both a and b cannot be zero.")

    old_r, r = a, b
    old_s, s = 1, 0
    old_t, t = 0, 1

    while r != 0:
        q = old_r // r
        old_r, r = r, old_r - q * r
        old_s, s = s, old_s - q * s
        old_t, t = t, old_t - q * t

    # Ensure gcd is non-negative
    if old_r < 0:
        old_r = -old_r
        old_s = -old_s
        old_t = -old_t

    div_steps: List[DivisionStep] = []
    sub_steps: List[str] = []

    if include_steps:
        _, div_steps = _euclidean_steps(a, b)
        non_zero_steps = [st for st in div_steps if st.remainder != 0]
        if not non_zero_steps:
            sub_steps.append(f"\\gcd({a}, {b}) = {old_r} = {a}({old_s}) + {b}({old_t})")
        else:
            for st in reversed(non_zero_steps):
                sub_steps.append(
                    f"{st.remainder} = {st.dividend} - {st.quotient} \\cdot {st.divisor}"
                )
            sub_steps.append(
                f"\\text{{Final: }} {old_r} = ({a})({old_s}) + ({b})({old_t})"
            )

    return BezoutResult(
        a=a,
        b=b,
        gcd=old_r,
        x=old_s,
        y=old_t,
        division_steps=div_steps,
        substitution_steps=sub_steps,
    )


def solve_diophantine(
    a: int, b: int, c: int, include_steps: bool = True
) -> DiophantineResult:
    """Solve linear Diophantine equation ax + by = c."""
    if a == 0 and b == 0:
        if c == 0:
            raise ValueError("0x + 0y = 0 has infinitely many trivial solutions.")
        return DiophantineResult(a=a, b=b, c=c, gcd=0, has_solution=False)

    bezout = compute_bezout(a, b, include_steps=include_steps)
    d = bezout.gcd

    if c % d != 0:
        return DiophantineResult(
            a=a, b=b, c=c, gcd=d, has_solution=False, bezout=bezout
        )

    scale = c // d
    x0 = bezout.x * scale
    y0 = bezout.y * scale
    step_x = b // d
    step_y = a // d

    return DiophantineResult(
        a=a,
        b=b,
        c=c,
        gcd=d,
        has_solution=True,
        x0=x0,
        y0=y0,
        step_x=step_x,
        step_y=step_y,
        bezout=bezout,
    )
