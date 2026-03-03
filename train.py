import platform
import sys
import subprocess
import os


def print_installed_packages():
    print("\n=== Installed Packages ===")
    try:
        result = subprocess.run(
            [sys.executable, "-m", "pip", "list"],
            capture_output=True,
            text=True,
            check=True,
        )
        print(result.stdout)
    except Exception as e:
        print(f"Could not retrieve packages: {e}")


def print_environment_variables():
    print("\n=== Environment Variables ===")
    for key, value in sorted(os.environ.items()):
        print(f"{key}={value}")


def main():
    print("=== Simple Training Script ===")
    print(f"Python version: {sys.version}")
    print(f"Platform: {platform.platform()}")
    print(f"Executable: {sys.executable}")
    print(f"Working directory: {os.getcwd()}")

    print_installed_packages()
    print_environment_variables()

    print("\nPretend we are training a model here...")


if __name__ == "__main__":
    main()

