import importlib
import sys


DEPENDENCIES = [
    "pandas",
    "numpy",
    "matplotlib",
]


def check_dependency(module_name: str) -> bool:
    try:
        module = importlib.import_module(module_name)

        version = getattr(module, "__version__", "unknown")

        print(
            f"[OK] {module_name} ({version}) "
            "- Ready"
        )
        return True

    except ImportError:
        print(
            f"[ERROR] Missing dependency: "
            f"{module_name}"
        )
        return False


def install_help() -> None:
    print("Install with pip:")
    print("pip install -r requirements.txt")

    print("Install with Poetry:")
    print("poetry install")


def main() -> None:
    print("LOADING STATUS: Loading programs...")
    print("Checking dependencies:")

    missing = False

    for dependency in DEPENDENCIES:
        if not check_dependency(dependency):
            missing = True

    if missing:
        install_help()
        sys.exit(1)

    import matplotlib.pyplot as plt
    import numpy as np
    import pandas as pd

    print("Analyzing Matrix data...")

    matrix_data = np.random.randint(
        0,
        100,
        size=1000
    )

    dataframe = pd.DataFrame(
        {"matrix_signal": matrix_data}
    )

    print(
        f"Processing "
        f"{len(dataframe)} data points..."
    )

    plt.figure(figsize=(10, 5))

    plt.plot(
        dataframe.index,
        dataframe["matrix_signal"]
    )

    plt.title("Matrix Signal Analysis")
    plt.xlabel("Signal Index")
    plt.ylabel("Signal Value")

    output = "matrix_analysis.png"

    print("Generating visualization...")

    plt.savefig(output)

    print("Analysis complete!")
    print(f"Results saved to: {output}")


if __name__ == "__main__":
    main()
