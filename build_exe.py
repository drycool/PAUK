#!/usr/bin/env python
"""
Build script for PAUK Spider Solitaire.

This script creates a standalone executable using PyInstaller.
"""

import os
import subprocess
import sys
import shutil
from pathlib import Path

def clean_build_dirs():
    """Clean previous build directories."""
    dirs_to_clean = ['build', 'dist', '__pycache__']
    
    for dir_name in dirs_to_clean:
        if os.path.exists(dir_name):
            print(f"Cleaning {dir_name}...")
            shutil.rmtree(dir_name, ignore_errors=True)
    
    # Clean .spec files
    for spec_file in Path('.').glob('*.spec'):
        print(f"Removing {spec_file}...")
        spec_file.unlink()

def build_executable():
    """Build the executable using PyInstaller."""
    print("Building PAUK Spider Solitaire executable...")
    
    # PyInstaller command with optimizations
    cmd = [
        'pyinstaller',
        '--onefile',                    # Single executable file
        '--windowed',                   # Hide console window (GUI app)
        '--name=PAUK-SpiderSolitaire',  # Executable name
        '--add-data=src;src',          # Include source directory
        '--hidden-import=pygame',       # Ensure pygame is included
        '--hidden-import=src.config.constants',
        '--hidden-import=src.models.card',
        '--hidden-import=src.models.pile',
        '--hidden-import=src.game.engine',
        '--hidden-import=src.game.rules',
        '--hidden-import=src.ui.renderer',
        '--hidden-import=src.ui.events',
        '--exclude-module=tkinter',     # Exclude unused modules
        '--exclude-module=matplotlib',
        '--exclude-module=numpy',
        '--clean',                      # Clean build cache
        'pauk.py'                      # Entry point
    ]
    
    try:
        result = subprocess.run(cmd, check=True, capture_output=True, text=True)
        print("✓ Build successful!")
        return True
    except subprocess.CalledProcessError as e:
        print(f"✗ Build failed: {e}")
        print("STDOUT:", e.stdout)
        print("STDERR:", e.stderr)
        return False

def create_distribution_package():
    """Create a distribution package with the executable."""
    print("Creating distribution package...")
    
    dist_dir = Path("PAUK-Distribution")
    if dist_dir.exists():
        shutil.rmtree(dist_dir)
    
    dist_dir.mkdir()
    
    # Copy executable
    exe_path = Path("dist/PAUK-SpiderSolitaire.exe")
    if exe_path.exists():
        shutil.copy2(exe_path, dist_dir / "PAUK-SpiderSolitaire.exe")
        print(f"✓ Executable copied to {dist_dir}")
    
    # Copy documentation
    docs_to_copy = ["README.md", "DEPLOYMENT.md"]
    for doc in docs_to_copy:
        if Path(doc).exists():
            shutil.copy2(doc, dist_dir / doc)
            print(f"✓ {doc} copied")
    
    # Create a simple README for the distribution
    dist_readme = dist_dir / "HOW-TO-RUN.txt"
    with open(dist_readme, 'w') as f:
        f.write("""PAUK Spider Solitaire - Standalone Version

HOW TO RUN:
===========
1. Double-click PAUK-SpiderSolitaire.exe to start the game
2. No installation required - this is a portable executable
3. The game window will open automatically

CONTROLS:
=========
- Mouse: Click and drag to move cards
- Escape: Cancel current selection
- F2: Start new game

SYSTEM REQUIREMENTS:
===================
- Windows 10 or later
- Minimum 50MB free disk space
- 1000x700 or higher screen resolution

For more information, see README.md

Enjoy playing PAUK Spider Solitaire!
""")
    
    print(f"✓ Distribution package created in: {dist_dir.absolute()}")
    
    # Show file sizes
    exe_size = exe_path.stat().st_size / (1024 * 1024) if exe_path.exists() else 0
    print(f"✓ Executable size: {exe_size:.1f} MB")

def main():
    """Main build process."""
    print("PAUK Spider Solitaire - Build Script")
    print("====================================")
    
    # Check if we're in the right directory
    if not Path('pauk.py').exists():
        print("Error: pauk.py not found. Please run this script from the project root.")
        sys.exit(1)
    
    # Check if PyInstaller is available
    try:
        subprocess.run(['pyinstaller', '--version'], check=True, capture_output=True)
    except (subprocess.CalledProcessError, FileNotFoundError):
        print("Error: PyInstaller not found. Please install it:")
        print("pip install pyinstaller")
        sys.exit(1)
    
    # Build process
    try:
        # Step 1: Clean previous builds
        clean_build_dirs()
        
        # Step 2: Build executable
        if not build_executable():
            sys.exit(1)
        
        # Step 3: Create distribution package
        create_distribution_package()
        
        print("\n" + "="*50)
        print("BUILD COMPLETED SUCCESSFULLY!")
        print("="*50)
        print("You can find:")
        print("- Executable: dist/PAUK-SpiderSolitaire.exe")
        print("- Distribution package: PAUK-Distribution/")
        print("\nThe executable is standalone and doesn't require Python installation.")
        
    except KeyboardInterrupt:
        print("\nBuild cancelled by user.")
        sys.exit(1)
    except Exception as e:
        print(f"Unexpected error: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()