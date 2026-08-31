"""
Master Script for Generating All ML-Enhanced Heat-Health Attribution Diagrams
==============================================================================

This script generates all five comprehensive ML-integrated diagrams for
heat-health attribution research. Each diagram is optimized for publication
quality and Figma editing.

Diagrams Generated:
1. ML-Enhanced Attribution Framework - Integration overview
2. Methods Comparison - Traditional vs ML vs Hybrid approaches
3. Deep Learning Architecture - Technical neural network design
4. Explainable AI Workflow - Interpretability and transparency
5. Spatial-Temporal Pipeline - End-to-end data processing

Usage:
    python generate_ml_diagrams.py

Output:
    - SVG files (optimized for Figma) in ../figures/
    - PNG files (for preview) in ../figures/
    - Generation report printed to console

Author: Climate-Health Attribution Team
Date: October 2025
"""

import sys
import os
from pathlib import Path
import time

# Add parent directory to path for imports
sys.path.append(str(Path(__file__).parent))

# Import all diagram generation functions
from ml_01_enhanced_framework import create_ml_enhanced_framework
from ml_02_methods_comparison import create_methods_comparison
from ml_03_deep_learning_architecture import create_deep_learning_architecture
from ml_04_explainable_ai_workflow import create_explainable_ai_workflow
from ml_05_spatial_temporal_pipeline import create_spatial_temporal_pipeline

import matplotlib.pyplot as plt


def generate_all_ml_diagrams():
    """
    Generate all ML-enhanced heat-health attribution diagrams.
    """

    print("=" * 80)
    print("ML-ENHANCED HEAT-HEALTH ATTRIBUTION DIAGRAM GENERATOR")
    print("=" * 80)
    print()

    # Base output directory
    # Output is resolved relative to this script so the repository is portable.
    base_dir = Path(__file__).resolve().parent.parent
    figures_dir = base_dir / 'figures'

    # Ensure figures directory exists
    figures_dir.mkdir(parents=True, exist_ok=True)

    # List of diagrams to generate
    diagrams = [
        {
            'name': 'ML-Enhanced Attribution Framework',
            'function': create_ml_enhanced_framework,
            'output_base': 'ml_01_enhanced_framework',
            'description': 'Shows ML integration at each stage of attribution pipeline'
        },
        {
            'name': 'Traditional vs ML vs Hybrid Methods',
            'function': create_methods_comparison,
            'output_base': 'ml_02_methods_comparison',
            'description': 'Compares traditional DLNM, pure ML, and hybrid approaches'
        },
        {
            'name': 'Deep Learning Architecture',
            'function': create_deep_learning_architecture,
            'output_base': 'ml_03_deep_learning_architecture',
            'description': 'Technical diagram of ConvLSTM + Attention architecture'
        },
        {
            'name': 'Explainable AI Workflow',
            'function': create_explainable_ai_workflow,
            'output_base': 'ml_04_explainable_ai_workflow',
            'description': 'XAI methods (SHAP, LIME, attention) for interpretability'
        },
        {
            'name': 'Spatial-Temporal ML Pipeline',
            'function': create_spatial_temporal_pipeline,
            'output_base': 'ml_05_spatial_temporal_pipeline',
            'description': 'End-to-end pipeline from data to predictions'
        },
    ]

    total_diagrams = len(diagrams)
    successful = 0
    failed = []

    print(f"Generating {total_diagrams} ML-enhanced diagrams...\n")

    for i, diagram in enumerate(diagrams, 1):
        try:
            print(f"[{i}/{total_diagrams}] Generating: {diagram['name']}")
            print(f"    Description: {diagram['description']}")

            # Start timer
            start_time = time.time()

            # Generate the diagram
            fig, ax = diagram['function']()

            # Save as SVG (optimized for Figma)
            svg_path = figures_dir / f"{diagram['output_base']}.svg"
            plt.savefig(svg_path, format='svg', bbox_inches='tight', dpi=300)
            print(f"    ✓ SVG saved: {svg_path.name}")

            # Save as PNG (for preview)
            png_path = figures_dir / f"{diagram['output_base']}.png"
            plt.savefig(png_path, format='png', bbox_inches='tight', dpi=300)
            print(f"    ✓ PNG saved: {png_path.name}")

            # Close figure to free memory
            plt.close(fig)

            # Calculate time
            elapsed = time.time() - start_time
            print(f"    Time: {elapsed:.2f}s")
            print()

            successful += 1

        except Exception as e:
            print(f"    ✗ ERROR: {str(e)}")
            print()
            failed.append(diagram['name'])

    # Print summary
    print("=" * 80)
    print("GENERATION SUMMARY")
    print("=" * 80)
    print(f"Total diagrams: {total_diagrams}")
    print(f"Successful: {successful}")
    print(f"Failed: {len(failed)}")

    if failed:
        print("\nFailed diagrams:")
        for name in failed:
            print(f"  - {name}")

    print("\nAll diagrams saved to:")
    print(f"  {figures_dir}")

    print("\n" + "=" * 80)
    print("DIAGRAM DESCRIPTIONS")
    print("=" * 80)
    for diagram in diagrams:
        print(f"\n{diagram['name']}")
        print(f"  File: {diagram['output_base']}.svg / .png")
        print(f"  Description: {diagram['description']}")

    print("\n" + "=" * 80)
    print("FIGMA OPTIMIZATION NOTES")
    print("=" * 80)
    print("""
All SVG files are optimized for editing in Figma:

1. Clean Structure:
   - Organized layers and groups
   - Semantic naming conventions
   - No unnecessary complexity

2. Editable Elements:
   - Text remains as text (not converted to paths)
   - Colors are easy to modify
   - Proper spacing and alignment

3. Professional Quality:
   - 300 DPI resolution
   - Colorblind-safe palettes
   - Publication-ready typography

4. Import to Figma:
   - File → Import → Select SVG
   - All elements will be editable
   - Maintain vector quality at any scale
    """)

    print("=" * 80)
    print("REGENERATION INSTRUCTIONS")
    print("=" * 80)
    print("""
To regenerate individual diagrams:
    python ml_01_enhanced_framework.py
    python ml_02_methods_comparison.py
    python ml_03_deep_learning_architecture.py
    python ml_04_explainable_ai_workflow.py
    python ml_05_spatial_temporal_pipeline.py

To regenerate all diagrams:
    python generate_ml_diagrams.py

To customize:
    1. Open the relevant script (ml_XX_*.py)
    2. Modify the create_*() function
    3. Adjust colors, text, layout as needed
    4. Run the script to regenerate
    """)

    print("\n" + "=" * 80)
    print(f"Generation complete! {successful}/{total_diagrams} diagrams created successfully.")
    print("=" * 80)


if __name__ == "__main__":
    generate_all_ml_diagrams()
