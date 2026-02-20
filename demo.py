"""
Quick demo script to showcase the ML pipeline.
Run this to demonstrate the complete workflow.
"""
import subprocess
import sys
from pathlib import Path


def run_demo():
    """Run a complete demo of the ML pipeline."""
    print("=" * 60)
    print("ML PROJECT DEMO")
    print("=" * 60)
    
    # Check if data exists
    data_path = Path("data/raw/dataset.csv")
    if not data_path.exists():
        print("\n[1/3] Generating sample data...")
        print("-" * 60)
        subprocess.run([sys.executable, "src/generate_sample_data.py"])
    else:
        print("\n[1/3] Dataset found, skipping generation...")
        print(f"   Using: {data_path}")
    
    print("\n[2/3] Running training pipeline...")
    print("-" * 60)
    subprocess.run([
        sys.executable, 
        "src/train.py", 
        "--config", 
        "configs/config.yaml"
    ])
    
    print("\n" + "=" * 60)
    print("DEMO COMPLETE!")
    print("=" * 60)
    print("\nCheck results in:")
    print("   - models/best_model.pkl - Trained model")
    print("   - results/evaluation_report.txt - Performance metrics")
    print("   - results/plots/ - Visualizations")
    print("\n" + "=" * 60)


if __name__ == "__main__":
    run_demo()
