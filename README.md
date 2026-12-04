# Number Theory Calculators

A clean, modular **Flask** web application for number theory algorithms and step-by-step proofs, built for Number Theory assessments at [De La Salle University - Dasmariñas](https://www.dlsud.edu.ph/).

## Calculators

* **GCD & Euclidean Algorithm (`/gcd`):** Computes $\gcd(a_1, a_2, \dots, a_n)$ for two or more integers with optional step-by-step Euclidean division tables.
* **LCM Calculator (`/lcm`):** Computes $\mathrm{lcm}(a_1, a_2, \dots, a_n)$ via pairwise GCD reduction.
* **Extended Euclidean & Bézout's Identity (`/bezout`):** Finds integers $x$ and $y$ such that $\gcd(a, b) = ax + by$, with forward division and backward substitution steps.
* **Linear Diophantine Equation (`/diophantine`):** Solves $ax + by = c$ for integer solutions, providing particular and general solutions when $\gcd(a, b) \mid c$.

## Setup & Run

### Prerequisites

* Python 3.12 or higher

### Installation

```bash
git clone https://github.com/franciskendrick/number-theory-calculators.git
cd number-theory-calculators
pip install -r requirements.txt
```

### Run the Flask App

```bash
python app.py
```

Then open `http://127.0.0.1:5000/` in your browser.
