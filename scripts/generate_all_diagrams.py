#!/usr/bin/env python3
"""
Generate All Heat Health Attribution Diagrams

This script runs all the conceptual diagram scripts to generate
publication-ready figures for explaining heat health attribution methods.

Usage:
    python generate_all_diagrams.py
"""

import subprocess
import sys
from pathlib import Path

def run_script(script_name):
    """Run a Python script and report status"""
    script_path = Path(__file__).parent / script_name

    print(f"\n{'='*60}")
    print(f"Running: {script_name}")
    print('='*60)

    try:
        result = subprocess.run(
            [sys.executable, str(script_path)],
            capture_output=True,
            text=True,
            timeout=60
        )

        if result.returncode == 0:
            print(f"✓ SUCCESS: {script_name}")
            if result.stdout:
                print(result.stdout)
        else:
            print(f"✗ FAILED: {script_name}")
            print(f"Error: {result.stderr}")
            return False

    except subprocess.TimeoutExpired:
        print(f"✗ TIMEOUT: {script_name} took too long")
        return False
    except Exception as e:
        print(f"✗ ERROR running {script_name}: {e}")
        return False

    return True

def main():
    """Generate all diagrams"""
    print("="*60)
    print("Heat Health Attribution Conceptual Diagrams Generator")
    print("="*60)

    scripts = [
        "01_conceptual_framework.py",
        "02_exposure_response.py",
        "03_attribution_pathway.py",
        "04_dlnm_methodology.py"
    ]

    results = {}
    for script in scripts:
        results[script] = run_script(script)

    # Summary
    print("\n" + "="*60)
    print("SUMMARY")
    print("="*60)

    success_count = sum(results.values())
    total_count = len(results)

    for script, success in results.items():
        status = "✓" if success else "✗"
        print(f"{status} {script}")

    print(f"\nCompleted: {success_count}/{total_count} diagrams generated successfully")

    if success_count == total_count:
        print("\n🎉 All diagrams generated successfully!")
        print("Check the ../figures/ directory for output files (SVG and PNG)")
        return 0
    else:
        print("\n⚠ Some diagrams failed to generate. Check errors above.")
        return 1

if __name__ == "__main__":
    sys.exit(main())
