import os
import site
import sys


def is_virtual_environment() -> bool:
    return (
        hasattr(sys, "real_prefix")
        or sys.base_prefix != sys.prefix
    )


def main() -> None:
    if is_virtual_environment():
        env_name = os.path.basename(sys.prefix)

        print("MATRIX STATUS: Welcome to the construct")
        print(f"Current Python: {sys.executable}")
        print(f"Virtual Environment: {env_name}")
        print(f"Environment Path: {sys.prefix}")
        print("SUCCESS: You're in an isolated environment!")
        print(
            "Safe to install packages without affecting"
        )
        print("the global system.")
        print("Package installation path:")

        paths = site.getsitepackages()

        if paths:
            print(paths[0])

    else:
        print("MATRIX STATUS: You're still plugged in")
        print(f"Current Python: {sys.executable}")
        print("Virtual Environment: None detected")
        print("WARNING: You're in the global environment!")
        print(
            "The machines can see everything you install."
        )
        print("To enter the construct, run:")
        print("python -m venv matrix_env")
        print(
            "source matrix_env/bin/activate # On Unix"
        )
        print(
            "matrix_env\\Scripts\\activate "
            "# On Windows"
        )
        print("Then run this program again.")


if __name__ == "__main__":
    main()
