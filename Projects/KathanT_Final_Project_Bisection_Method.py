import matplotlib.pyplot as plt
import numpy as np


def build_function(expr_str: str):
  safe_builtins = {"__import__": __import__, "abs": abs, "min": min, "max": max, "pow": pow, "round": round,}
  allowed = {"x": None, "np": np,"sqrt": np.sqrt,}
  compiled = compile(expr_str, "<polynomial>", "eval")

  def f(x_val):
    namespace = dict(allowed)
    namespace["x"] = x_val
    return eval(compiled, safe_builtins, namespace)

  return f


def plot_polynomial(f, expr_str: str, guesses=None, root=None):
    x_vals = np.linspace(-10, 10, 1000)
    y_vals = f(x_vals)

    plt.figure(figsize=(8, 5))
    plt.plot(x_vals, y_vals, label=f"f(x) = {expr_str}", linewidth=2)
    plt.axhline(0, color="black", linewidth=0.8)
    plt.axvline(0, color="black", linewidth=0.8)

    if guesses is not None:
        g1, g2 = guesses
        plt.scatter([g1, g2], [f(g1), f(g2)], color="orange", zorder=5, label="Initial Guesses")

    if root is not None:
        plt.scatter([root], [f(root)], color="red", zorder=6, label=f"Root ≈ {root:.6f}")

    plt.xlim(-10, 10)
    plt.title(f"Bisection Method: f(x) = {expr_str} on [-10, 10]")
    plt.xlabel("x")
    plt.ylabel("f(x)")
    plt.grid(True, linestyle="--", alpha=0.6)
    plt.legend()
    plt.tight_layout()
    plt.show()


def bisection_method(f, a: float, b: float, tol: float = 1e-6, max_iter: int = 1000):
    fa = f(a)
    fb = f(b)

    if fa == 0:
        return a, 0
    if fb == 0:
        return b, 0
    if fa * fb > 0:
        raise ValueError(
            f"Invalid bracket [{a}, {b}]: f({a})={fa} and f({b})={fb} must have opposite signs."
        )

    iterations = 0
    while (b - a) >= tol and iterations < max_iter:
        iterations += 1
        midpoint = (a + b) / 2.0
        f_mid = f(midpoint)

        if f_mid == 0:
            return midpoint, iterations
        if fa * f_mid < 0:
            b = midpoint
            fb = f_mid
        else:
            a = midpoint
            fa = f_mid

    root = (a + b) / 2.0
    return root, iterations


def main():
    expr_str = input("Enter a polynomial:\n").strip()
    f = build_function(expr_str)

    plot_polynomial(f, expr_str)

    a = float(input("Enter first initial guess: "))
    b = float(input("Enter second initial guess: "))
    tol = 0.000001

    root, iterations = bisection_method(f, a, b, tol=tol)
    print(f"Approximate root: {root:.8f}")
    print(f"Iterations: {iterations}")

    plot_polynomial(f, expr_str, guesses=(a, b), root=root)


if __name__ == "__main__":
    main()