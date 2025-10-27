import subprocess
import sys
import os

def run_command(command):
    print(f"Running: {command}")
    result = subprocess.run(command, shell=True)
    if result.returncode != 0:
        print(f"Error executing: {command}")
        sys.exit(result.returncode)

def main():
    # Step 1: Create virtual environment 'venv'
    run_command("python -m venv venv")

    # Step 2: Activate virtual environment for this script's subprocess (works only within script)
    activate_script = os.path.join("venv", "Scripts", "activate")
    if os.name == 'nt':  # Windows
        activate_command = os.path.join("venv", "Scripts", "activate.bat")
    else:
        activate_command = f"source venv/bin/activate"

    print("\nVirtual environment created.")

    # Step 3: Install packages (add any required packages to this list)
    packages = []
    if packages:
        print("\nInstalling packages inside virtual environment...")
        for package in packages:
            run_command(f"venv\\Scripts\\pip install {package}")
    else:
        print("\nNo packages specified to install.")

    print("\nTo activate your virtual environment in this terminal, run:")
    print(r"venv\Scripts\activate")
    print("\nThen you can run your app:")
    print("python regex_powered_search.py")
    print("\nTo build your package distribution (optional), run:")
    print("python setup.py sdist bdist_wheel")

if __name__ == "__main__":
    main()
    