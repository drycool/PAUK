"""
Setup script for PAUK Spider Solitaire game.

This script helps set up the environment and install dependencies.
"""

import subprocess
import sys
import os


def check_python_version():
    """Check if Python version is compatible."""
    version = sys.version_info
    if version.major < 3 or (version.major == 3 and version.minor < 8):
        print(f"Error: Python 3.8+ is required, but you have {version.major}.{version.minor}")
        return False
    print(f"✓ Python {version.major}.{version.minor}.{version.micro} is compatible")
    return True


def install_requirements():
    """Install required packages."""
    print("Installing requirements...")
    try:
        subprocess.check_call([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"])
        print("✓ Requirements installed successfully")
        return True
    except subprocess.CalledProcessError as e:
        print(f"Error installing requirements: {e}")
        return False


def test_pygame_import():
    """Test if pygame can be imported."""
    try:
        import pygame
        print("✓ Pygame imported successfully")
        return True
    except ImportError as e:
        print(f"Error importing pygame: {e}")
        return False


def run_tests():
    """Run unit tests if possible."""
    print("Running unit tests...")
    try:
        import unittest
        # Change to project directory
        os.chdir(os.path.dirname(os.path.abspath(__file__)))
        
        # Run tests
        loader = unittest.TestLoader()
        suite = loader.discover('tests', pattern='test_*.py')
        runner = unittest.TextTestRunner(verbosity=2)
        result = runner.run(suite)
        
        if result.wasSuccessful():
            print("✓ All tests passed")
            return True
        else:
            print(f"✗ {len(result.failures)} tests failed, {len(result.errors)} errors")
            return False
    except Exception as e:
        print(f"Error running tests: {e}")
        return False


def main():
    """Main setup function."""
    print("PAUK Spider Solitaire - Setup Script")
    print("====================================")
    
    success = True
    
    # Check Python version
    if not check_python_version():
        success = False
    
    # Install requirements
    if success and not install_requirements():
        success = False
    
    # Test pygame import
    if success and not test_pygame_import():
        success = False
    
    # Run tests
    if success:
        run_tests()
    
    if success:
        print("\n✓ Setup completed successfully!")
        print("\nTo run the game:")
        print("python src/main.py")
        print("\nTo run tests:")
        print("python -m unittest discover tests -v")
    else:
        print("\n✗ Setup failed. Please check the errors above.")
        sys.exit(1)


if __name__ == "__main__":
    main()