#!/usr/bin/env python3
"""
Setup script for Addiction Chatbot
Helps users configure and run the application
"""

import os
import sys
import subprocess

def print_header(text):
    print("\n" + "="*60)
    print(f"  {text}")
    print("="*60 + "\n")

def check_python_version():
    """Check if Python version is 3.8+"""
    version = sys.version_info
    if version.major < 3 or (version.major == 3 and version.minor < 8):
        print(f"❌ Python 3.8+ required (you have {version.major}.{version.minor})")
        sys.exit(1)
    print(f"✅ Python {version.major}.{version.minor} detected")

def create_env_file():
    """Create .env file from template"""
    if os.path.exists(".env"):
        print("✅ .env file already exists")
        return

    if os.path.exists(".env.example"):
        with open(".env.example", "r") as f:
            content = f.read()
        with open(".env", "w") as f:
            f.write(content)
        print("✅ Created .env file from template")
    else:
        # Create default .env
        with open(".env", "w") as f:
            f.write("GOOGLE_API_KEY=your_gemini_api_key_here\n")
        print("✅ Created .env file (template not found)")

def setup_virtual_env():
    """Create virtual environment"""
    venv_path = "venv"

    if os.path.exists(venv_path):
        print(f"✅ Virtual environment already exists")
        return venv_path

    print(f"📦 Creating virtual environment...")
    subprocess.run([sys.executable, "-m", "venv", venv_path], check=True)
    print(f"✅ Virtual environment created")
    return venv_path

def install_requirements():
    """Install Python packages"""
    print("📦 Installing dependencies...")

    if sys.platform == "win32":
        pip_cmd = "venv\\Scripts\\pip.exe"
    else:
        pip_cmd = "venv/bin/pip"

    subprocess.run([pip_cmd, "install", "-r", "requirements.txt"], check=True)
    print("✅ Dependencies installed")

def get_api_key():
    """Help user get and configure API key"""
    print_header("🔑 Google Gemini API Setup")

    print("To get your API key:")
    print("1. Go to https://makersuite.google.com/app/apikey")
    print("2. Click 'Create API Key'")
    print("3. Copy the key")

    api_key = input("\nEnter your Google Gemini API key (or press Enter to skip): ").strip()

    if api_key:
        with open(".env", "w") as f:
            f.write(f"GOOGLE_API_KEY={api_key}\n")
        print("✅ API key saved to .env")
    else:
        print("⚠️  Skipped. You can add it later to .env file")

def main():
    print_header("🤖 Addiction Chatbot Setup")

    # Check Python version
    print("1️⃣ Checking Python version...")
    check_python_version()

    # Create .env file
    print("\n2️⃣ Setting up environment file...")
    create_env_file()

    # Setup virtual environment
    print("\n3️⃣ Creating virtual environment...")
    venv_path = setup_virtual_env()

    # Install requirements
    print("\n4️⃣ Installing Python packages...")
    install_requirements()

    # Get API key
    print("\n5️⃣ Configuring API key...")
    get_api_key()

    # Final instructions
    print_header("✅ Setup Complete!")

    print("Your chatbot is ready! 🎉\n")
    print("Next steps:")
    print("-" * 60)

    if sys.platform == "win32":
        print("1. Activate virtual environment:")
        print("   venv\\Scripts\\activate")
    else:
        print("1. Activate virtual environment:")
        print("   source venv/bin/activate")

    print("\n2. Start the chatbot:")
    print("   streamlit run app.py")
    print("\n3. Open http://localhost:8501 in your browser")
    print("-" * 60)
    print("\nFor more info, see README.md")

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n⚠️  Setup cancelled by user")
        sys.exit(0)
    except Exception as e:
        print(f"\n❌ Error during setup: {e}")
        sys.exit(1)
