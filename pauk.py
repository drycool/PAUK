#!/usr/bin/env python
"""
PAUK Spider Solitaire Game Launcher

Simple launcher script to run the PAUK game from the project root.
"""

import sys
import os

def main():
    """Launch the PAUK game."""
    try:
        # Add src directory to Python path
        src_dir = os.path.join(os.path.dirname(__file__), 'src')
        if src_dir not in sys.path:
            sys.path.insert(0, src_dir)
        
        # Import and run the game
        from src.main import main as game_main
        game_main()
        
    except KeyboardInterrupt:
        print("\nGame interrupted by user.")
        sys.exit(0)
    except ImportError as e:
        print(f"Import error: {e}")
        print("\nPlease make sure you're in the virtual environment:")
        print("  .venv\\Scripts\\activate  (Windows)")
        print("  source .venv/bin/activate  (Linux/Mac)")
        print("\nAnd that pygame is installed:")
        print("  pip install -r requirements.txt")
        sys.exit(1)
    except Exception as e:
        print(f"Error launching game: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()