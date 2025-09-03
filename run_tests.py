#!/usr/bin/env python
"""
Test runner script for PAUK Spider Solitaire.

This script ensures tests are run in the correct environment and provides
clear feedback about test results.
"""

import sys
import unittest
import os


def main():
    """Run all tests and provide clear feedback."""
    print("PAUK Spider Solitaire - Test Runner")
    print("===================================")
    
    # Change to project directory
    project_dir = os.path.dirname(os.path.abspath(__file__))
    os.chdir(project_dir)
    
    # Check if we can import pygame
    try:
        import pygame
        print(f"✓ Pygame {pygame.version.ver} imported successfully")
    except ImportError as e:
        print(f"✗ Failed to import pygame: {e}")
        print("\nPlease install pygame:")
        print("  pip install pygame==2.6.1")
        print("  or")
        print("  pip install -r requirements.txt")
        sys.exit(1)
    
    # Discover and run tests
    print("\nDiscovering and running tests...")
    loader = unittest.TestLoader()
    suite = loader.discover('tests', pattern='test_*.py')
    
    # Count tests
    test_count = suite.countTestCases()
    print(f"Found {test_count} tests")
    
    # Run tests with detailed output
    runner = unittest.TextTestRunner(verbosity=2, buffer=True)
    result = runner.run(suite)
    
    # Print summary
    print("\n" + "="*50)
    print("TEST SUMMARY")
    print("="*50)
    
    if result.wasSuccessful():
        print(f"✓ ALL {test_count} TESTS PASSED!")
        print("\nThe PAUK game is working correctly.")
        print("\nTo run the game:")
        print("  python src/main.py")
    else:
        print(f"✗ SOME TESTS FAILED:")
        print(f"  - Failures: {len(result.failures)}")
        print(f"  - Errors: {len(result.errors)}")
        print(f"  - Successful: {test_count - len(result.failures) - len(result.errors)}")
        
        if result.failures:
            print("\nFailures:")
            for test, traceback in result.failures:
                print(f"  - {test}: {traceback.split('AssertionError:')[-1].strip()}")
        
        if result.errors:
            print("\nErrors:")
            for test, traceback in result.errors:
                print(f"  - {test}: {traceback.split('Error:')[-1].strip()}")
    
    return 0 if result.wasSuccessful() else 1


if __name__ == "__main__":
    exit_code = main()
    sys.exit(exit_code)