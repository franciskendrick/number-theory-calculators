"""Flask web application for Number Theory Calculators."""

import re
from typing import List

from flask import Flask, render_template, request

from number_theory import (
    compute_bezout,
    compute_gcd,
    compute_lcm,
    solve_diophantine,
)

app = Flask(__name__)


def _parse_int_list(raw: str) -> List[int]:
    """Parse comma- or space-separated integers from form input."""
    tokens = [t for t in re.split(r"[\s,]+", raw.strip()) if t]
    if len(tokens) < 2:
        raise ValueError("Please enter at least two integers separated by commas or spaces.")
    try:
        return [int(t) for t in tokens]
    except ValueError as exc:
        raise ValueError("All inputs must be valid integers.") from exc


@app.route("/")
def index():
    """Render the calculator directory home page."""
    return render_template("index.html")


@app.route("/gcd", methods=["GET", "POST"])
def gcd_page():
    """GCD & Euclidean Algorithm calculator."""
    result = None
    error = None
    raw_numbers = "48, 18"
    show_steps = True

    if request.method == "POST":
        raw_numbers = request.form.get("numbers", "")
        show_steps = request.form.get("show_steps") == "on"
        try:
            numbers = _parse_int_list(raw_numbers)
            result = compute_gcd(numbers, include_steps=show_steps)
        except ValueError as exc:
            error = str(exc)

    return render_template(
        "gcd.html",
        raw_numbers=raw_numbers,
        show_steps=show_steps,
        result=result,
        error=error,
    )


@app.route("/lcm", methods=["GET", "POST"])
def lcm_page():
    """LCM calculator."""
    result = None
    error = None
    raw_numbers = "12, 18, 24"
    show_steps = True

    if request.method == "POST":
        raw_numbers = request.form.get("numbers", "")
        show_steps = request.form.get("show_steps") == "on"
        try:
            numbers = _parse_int_list(raw_numbers)
            result = compute_lcm(numbers, include_steps=show_steps)
        except ValueError as exc:
            error = str(exc)

    return render_template(
        "lcm.html",
        raw_numbers=raw_numbers,
        show_steps=show_steps,
        result=result,
        error=error,
    )


@app.route("/bezout", methods=["GET", "POST"])
def bezout_page():
    """Extended Euclidean Algorithm & Bézout's Identity calculator."""
    result = None
    error = None
    a_val = "240"
    b_val = "46"
    show_steps = True

    if request.method == "POST":
        a_val = request.form.get("a", "").strip()
        b_val = request.form.get("b", "").strip()
        show_steps = request.form.get("show_steps") == "on"
        try:
            a = int(a_val)
            b = int(b_val)
            result = compute_bezout(a, b, include_steps=show_steps)
        except ValueError as exc:
            error = str(exc) if "zero" in str(exc) else "Please enter valid integers for a and b."

    return render_template(
        "bezout.html",
        a_val=a_val,
        b_val=b_val,
        show_steps=show_steps,
        result=result,
        error=error,
    )


@app.route("/diophantine", methods=["GET", "POST"])
def diophantine_page():
    """Linear Diophantine Equation (ax + by = c) calculator."""
    result = None
    error = None
    a_val = "15"
    b_val = "21"
    c_val = "3"
    show_steps = True

    if request.method == "POST":
        a_val = request.form.get("a", "").strip()
        b_val = request.form.get("b", "").strip()
        c_val = request.form.get("c", "").strip()
        show_steps = request.form.get("show_steps") == "on"
        try:
            a = int(a_val)
            b = int(b_val)
            c = int(c_val)
            result = solve_diophantine(a, b, c, include_steps=show_steps)
        except ValueError as exc:
            error = str(exc) if "trivial" in str(exc) else "Please enter valid integers for a, b, and c."

    return render_template(
        "diophantine.html",
        a_val=a_val,
        b_val=b_val,
        c_val=c_val,
        show_steps=show_steps,
        result=result,
        error=error,
    )


if __name__ == "__main__":
    app.run(debug=True)
