"""
Helper script to install PyTorch with RTX 50 series (sm_120) support
Run this script to upgrade your PyTorch installation for RTX 5050 compatibility
"""

import subprocess
import sys

print("=" * 70)
print("PyTorch Installation Helper for RTX 50 Series GPUs")
print("=" * 70)
print("\nThis script will help you install PyTorch with support for RTX 5050 (sm_120)")
print("\nOptions:")
print("1. PyTorch 2.8.0+ with CUDA 12.8 (Recommended)")
print("2. RTX 50 compatibility package (rtx50-compat)")
print("3. PyTorch nightly with CUDA 13.0 (Latest)")
print("4. Exit")
print()

choice = input("Enter your choice (1-4): ").strip()

if choice == "1":
    print("\nInstalling PyTorch 2.8.0 with CUDA 12.8...")
    cmd = [
        sys.executable, "-m", "pip", "install", 
        "torch==2.8.0", "torchvision", "torchaudio",
        "--index-url", "https://download.pytorch.org/whl/cu128"
    ]
    subprocess.run(cmd)
    print("\n✓ Installation complete!")
    print("Please restart your Python environment and run TorchVision_test.py again.")

elif choice == "2":
    print("\nInstalling rtx50-compat package...")
    cmd = [sys.executable, "-m", "pip", "install", "rtx50-compat"]
    subprocess.run(cmd)
    print("\n✓ Installation complete!")
    print("Note: You need to import rtx50_compat before torch in your code:")
    print("  import rtx50_compat")
    print("  import torch")

elif choice == "3":
    print("\nInstalling PyTorch nightly with CUDA 13.0...")
    cmd = [
        sys.executable, "-m", "pip", "install", 
        "--pre", "torch", "torchvision", "torchaudio",
        "--index-url", "https://download.pytorch.org/whl/nightly/cu130"
    ]
    subprocess.run(cmd)
    print("\n✓ Installation complete!")
    print("Please restart your Python environment and run TorchVision_test.py again.")

elif choice == "4":
    print("Exiting...")
    sys.exit(0)

else:
    print("Invalid choice. Exiting...")
    sys.exit(1)

print("\n" + "=" * 70)
print("After installation, verify GPU support:")
print("=" * 70)
print("""
import torch
print(f"PyTorch version: {torch.__version__}")
print(f"CUDA available: {torch.cuda.is_available()}")
if torch.cuda.is_available():
    print(f"GPU: {torch.cuda.get_device_name(0)}")
    # Test GPU
    x = torch.randn(10, 10).cuda()
    y = torch.matmul(x, x)
    print("✓ GPU test successful!")
""")


