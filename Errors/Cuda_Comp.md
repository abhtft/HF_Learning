
(venv) D:\Github_Codes\Huggingface>python TorchVision_test.py
======================================================================
CNN Performance Test: CPU vs GPU on Colored Image Dataset
======================================================================

PyTorch version: 2.5.1+cu121
CUDA available: True
D:\Github_Codes\Huggingface\venv\Lib\site-packages\torch\cuda\__init__.py:235: UserWarning:
NVIDIA GeForce RTX 5050 Laptop GPU with CUDA capability sm_120 is not compatible with the current PyTorch installation.
The current PyTorch install supports CUDA capabilities sm_50 sm_60 sm_61 sm_70 sm_75 sm_80 sm_86 sm_90.
If you want to use the NVIDIA GeForce RTX 5050 Laptop GPU GPU with PyTorch, please check the instructions at https://pytorch.org/get-started/locally/

  warnings.warn(
GPU: NVIDIA GeForce RTX 5050 Laptop GPU
GPU Memory: 7.96 GB
Compute Capability: sm_120
✓ GPU is compatible and ready to use!

======================================================================

Loading CIFAR-10 dataset...
(This may take a moment on first run as it downloads the dataset)
Files already downloaded and verified
Files already downloaded and verified
Files already downloaded and verified
Files already downloaded and verified

======================================================================
TRAINING ON CPU
======================================================================
Batch size: 64
Number of epochs: 3
Total samples: 150000
----------------------------------------------------------------------
  Batch 0/782, Loss: 2.3178, Acc: 15.62%
  Batch 50/782, Loss: 2.0499, Acc: 19.12%
  Batch 100/782, Loss: 1.8006, Acc: 22.17%
  Batch 150/782, Loss: 1.6958, Acc: 24.40%
  Batch 200/782, Loss: 1.6221, Acc: 26.40%
  Batch 250/782, Loss: 1.7917, Acc: 28.24%
  Batch 300/782, Loss: 1.6039, Acc: 29.87%
  Batch 350/782, Loss: 1.6558, Acc: 31.05%
  Batch 400/782, Loss: 1.4787, Acc: 32.16%
  Batch 450/782, Loss: 1.6888, Acc: 32.99%
  Batch 500/782, Loss: 1.5267, Acc: 34.05%
  Batch 550/782, Loss: 1.5706, Acc: 34.86%
  Batch 600/782, Loss: 1.4145, Acc: 35.58%
  Batch 650/782, Loss: 1.4175, Acc: 36.33%
  Batch 700/782, Loss: 1.4023, Acc: 37.08%
  Batch 750/782, Loss: 1.3590, Acc: 37.70%
Epoch 1/3 completed in 39.92s, Loss: 1.6587, Accuracy: 38.02%
  Batch 0/782, Loss: 1.4568, Acc: 48.44%
  Batch 50/782, Loss: 1.3213, Acc: 46.81%
  Batch 100/782, Loss: 1.5785, Acc: 47.32%
  Batch 150/782, Loss: 1.2661, Acc: 47.82%
  Batch 200/782, Loss: 1.4632, Acc: 48.43%
  Batch 250/782, Loss: 1.5168, Acc: 48.79%
  Batch 300/782, Loss: 1.4177, Acc: 49.36%
  Batch 350/782, Loss: 1.2207, Acc: 49.44%
  Batch 400/782, Loss: 1.3150, Acc: 49.89%
  Batch 450/782, Loss: 1.2453, Acc: 50.27%
  Batch 500/782, Loss: 1.4615, Acc: 50.62%
  Batch 550/782, Loss: 1.3934, Acc: 50.81%
  Batch 600/782, Loss: 0.9721, Acc: 51.14%
  Batch 650/782, Loss: 1.4666, Acc: 51.47%
  Batch 700/782, Loss: 1.5387, Acc: 51.69%
  Batch 750/782, Loss: 1.0523, Acc: 51.94%
Epoch 2/3 completed in 44.32s, Loss: 1.3348, Accuracy: 52.08%
  Batch 0/782, Loss: 1.0423, Acc: 60.94%
  Batch 50/782, Loss: 1.4010, Acc: 58.18%
  Batch 100/782, Loss: 1.2648, Acc: 56.95%
  Batch 150/782, Loss: 0.9991, Acc: 57.17%
  Batch 200/782, Loss: 1.4005, Acc: 57.38%
  Batch 250/782, Loss: 1.2960, Acc: 57.26%
  Batch 300/782, Loss: 1.4547, Acc: 57.44%
  Batch 350/782, Loss: 1.1073, Acc: 57.74%
  Batch 400/782, Loss: 1.1668, Acc: 57.88%
  Batch 450/782, Loss: 1.0745, Acc: 57.76%
  Batch 500/782, Loss: 1.1809, Acc: 57.99%
  Batch 550/782, Loss: 1.2807, Acc: 58.10%
  Batch 600/782, Loss: 1.1804, Acc: 58.35%
  Batch 650/782, Loss: 1.1236, Acc: 58.38%
  Batch 700/782, Loss: 0.8969, Acc: 58.52%
  Batch 750/782, Loss: 1.0501, Acc: 58.60%
Epoch 3/3 completed in 54.12s, Loss: 1.1707, Accuracy: 58.67%

CPU Results:
  Total time: 138.37 seconds
  Training time: 138.37 seconds
  Time per sample: 0.9224 ms
  Samples per second: 1084.07
  Test Accuracy: 65.71%

======================================================================
TRAINING ON GPU
======================================================================
Batch size: 256
Number of epochs: 3
Total samples: 150000
----------------------------------------------------------------------
Warming up GPU...

⚠ GPU compatibility error during warmup: CUDA error: no kernel image is available for execution on the device
CUDA kernel errors might be asynchronously reported at some other API call, so the stacktrace below might be incorrect.
For debugging consider passing CUDA_LAUNCH_BLOCKING=1
Compile with `TORCH_USE_CUDA_DSA` to enable device-side assertions.

Falling back to CPU-only mode.

⚠ GPU not usable. Skipping GPU comparison.

======================================================================
Test completed (CPU only)!
======================================================================

