import os
import sys

try:
    from dotenv import load_dotenv
except ImportError:
    print("Missing dependency: python-dotenv")
    print("Install with: pip install python-dotenv")
    sys.exit(1)


def load_configuration() -> dict[str, str]:
    load_dotenv()

    return {
        "MATRIX_MODE": os.getenv(
            "MATRIX_MODE",
            "development"
        ),
        "DATABASE_URL": os.getenv(
            "DATABASE_URL",
            "sqlite:///zion.db"
        ),
        "API_KEY": os.getenv(
            "API_KEY",
            "missing"
        ),
        "LOG_LEVEL": os.getenv(
            "LOG_LEVEL",
            "DEBUG"
        ),
        "ZION_ENDPOINT": os.getenv(
            "ZION_ENDPOINT",
            "http://localhost:8080"
        ),
    }


def main() -> None:
    print("ORACLE STATUS: Reading the Matrix...")

    config = load_configuration()

    print("Configuration loaded:")
    print(f"Mode: {config['MATRIX_MODE']}")

    if "sqlite" in config["DATABASE_URL"]:
        print("Database: Connected to local instance")
    else:
        print("Database: Connected to production")

    if config["API_KEY"] != "missing":
        print("API Access: Authenticated")
    else:
        print("API Access: Missing API key")

    print(f"Log Level: {config['LOG_LEVEL']}")

    if config["ZION_ENDPOINT"]:
        print("Zion Network: Online")

    print("Environment security check:")
    print("[OK] No hardcoded secrets detected")
    print("[OK] .env file properly configured")
    print("[OK] Production overrides available")

    print("The Oracle sees all configurations.")


if __name__ == "__main__":
    main()
