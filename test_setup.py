"""
Test script for TopSpin API wrapper.

This script verifies that the TopSpin API wrapper is correctly installed and configured.
"""

import sys
from pathlib import Path


def test_import():
    """Test that TopSpin API module can be imported."""
    print("[Test 1] Testing TopSpin API import...")
    try:
        from topspin_api import TopSpinAPI
        print("  ✓ TopSpinAPI module imported successfully")
        return True
    except ImportError as e:
        print(f"  ✗ Import failed: {e}")
        return False


def test_initialization():
    """Test that TopSpin API can be initialized."""
    print("\n[Test 2] Testing TopSpin API initialization...")
    try:
        from topspin_api import TopSpinAPI
        api = TopSpinAPI(topspin_path="D:/topspin")
        print(f"  ✓ TopSpin API initialized")
        print(f"  ✓ Version: {api.get_version()}")
        print(f"  ✓ Installation: {api.get_installation_directory()}")
        return True
    except Exception as e:
        print(f"  ✗ Initialization failed: {e}")
        return False


def test_example_pulse_sequence_exists():
    """Test that example pulse sequence file exists."""
    print("\n[Test 3] Testing example pulse sequence file...")
    pulse_path = Path("D:/topspin/examdata/Cyclosporine/1/pulseprogram")

    if pulse_path.exists():
        print(f"  ✓ Example pulse sequence found: {pulse_path}")
        return True
    else:
        print(f"  ✗ Example pulse sequence not found: {pulse_path}")
        return False


def test_dependencies():
    """Test that required dependencies are installed."""
    print("\n[Test 4] Testing required dependencies...")
    dependencies = ["numpy", "xarray", "matplotlib"]

    all_ok = True
    for dep in dependencies:
        try:
            __import__(dep)
            print(f"  ✓ {dep}")
        except ImportError:
            print(f"  ✗ {dep} not installed")
            all_ok = False

    return all_ok


def main():
    """Run all tests."""
    print("="*70)
    print("TopSpin API Wrapper - Installation Test")
    print("="*70)

    results = []

    # Run tests
    results.append(("Import", test_import()))
    results.append(("Initialization", test_initialization()))
    results.append(("Example File", test_example_pulse_sequence_exists()))
    results.append(("Dependencies", test_dependencies()))

    # Summary
    print("\n" + "="*70)
    print("Test Summary")
    print("="*70)

    passed = sum(1 for _, result in results if result)
    total = len(results)

    for test_name, result in results:
        status = "✓ PASS" if result else "✗ FAIL"
        print(f"  {test_name}: {status}")

    print(f"\nResults: {passed}/{total} tests passed")

    if passed == total:
        print("\n✓ All tests passed! TopSpin API wrapper is ready to use.")
        return 0
    else:
        print("\n✗ Some tests failed. Please fix the issues above.")
        return 1


if __name__ == "__main__":
    sys.exit(main())
