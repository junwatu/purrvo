#!/usr/bin/env python3
"""
Setup script for KittenTTS project using uv
This script handles the installation of KittenTTS and all dependencies
"""

import subprocess
import sys
import os
from pathlib import Path


def run_command(command, description):
    """Run a command and handle errors"""
    print(f"🔧 {description}...")
    try:
        result = subprocess.run(command, shell=True, check=True, capture_output=True, text=True)
        print(f"✅ {description} completed successfully")
        if result.stdout.strip():
            print(f"   Output: {result.stdout.strip()}")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ {description} failed")
        print(f"   Error: {e.stderr.strip()}")
        return False


def check_uv_installed():
    """Check if uv is installed"""
    try:
        subprocess.run(["uv", "--version"], check=True, capture_output=True)
        return True
    except (subprocess.CalledProcessError, FileNotFoundError):
        return False


def install_uv():
    """Install uv if not present"""
    print("📦 Installing uv...")
    install_cmd = "curl -LsSf https://astral.sh/uv/install.sh | sh"
    return run_command(install_cmd, "Installing uv")


def setup_project():
    """Set up the KittenTTS project with uv"""
    print("🚀 Setting up KittenTTS project with uv")
    print("=" * 50)

    # Check if uv is installed
    if not check_uv_installed():
        print("⚠️  uv is not installed")
        if not install_uv():
            print("❌ Failed to install uv. Please install it manually:")
            print("   curl -LsSf https://astral.sh/uv/install.sh | sh")
            sys.exit(1)
    else:
        print("✅ uv is already installed")

    # Sync dependencies from pyproject.toml
    if not run_command("uv sync", "Installing project dependencies"):
        print("❌ Failed to install dependencies")
        sys.exit(1)

    # Install KittenTTS from the specific wheel
    kittentts_url = "https://github.com/KittenML/KittenTTS/releases/download/0.1/kittentts-0.1.0-py3-none-any.whl"
    if not run_command(f"uv pip install {kittentts_url}", "Installing KittenTTS"):
        print("❌ Failed to install KittenTTS")
        sys.exit(1)

    # Verify installation
    print("\n🔍 Verifying installation...")

    # Check if we can import the required modules
    test_imports = [
        "import fastapi; print('FastAPI:', fastapi.__version__)",
        "import uvicorn; print('Uvicorn:', uvicorn.__version__)",
        "import kittentts; print('KittenTTS: installed')",
        "import soundfile; print('SoundFile:', soundfile.__version__)",
        "import numpy; print('NumPy:', numpy.__version__)",
        "import pydantic; print('Pydantic:', pydantic.__version__)"
    ]

    for test_import in test_imports:
        if not run_command(f"uv run python -c \"{test_import}\"", f"Testing {test_import.split()[1]}"):
            print(f"⚠️  Warning: {test_import.split()[1]} import failed")

    print("\n" + "=" * 50)
    print("🎉 Setup completed successfully!")
    print("\n📋 Next steps:")
    print("1. Start the API server:")
    print("   uv run python run_api.py --reload")
    print("\n2. Test the API:")
    print("   uv run python test_simple.py")
    print("\n3. Or run comprehensive tests:")
    print("   uv run python test_api.py")
    print("\n4. Access the API documentation:")
    print("   http://localhost:8000/docs")


def main():
    """Main setup function"""
    if len(sys.argv) > 1 and sys.argv[1] == "--help":
        print("KittenTTS Setup Script")
        print("Usage: python setup.py")
        print("\nThis script will:")
        print("- Install uv if not present")
        print("- Install all project dependencies")
        print("- Install KittenTTS from GitHub releases")
        print("- Verify the installation")
        return

    # Change to the project directory
    script_dir = Path(__file__).parent
    os.chdir(script_dir)

    setup_project()


if __name__ == "__main__":
    main()
