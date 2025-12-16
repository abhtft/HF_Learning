import torch
import time

print("=" * 50)
print("PyTorch GPU Test")
print("=" * 50)

# Basic information
print(f"\nPyTorch version: {torch.__version__}")
print(f"CUDA available: {torch.cuda.is_available()}")

if torch.cuda.is_available():
    print(f"CUDA version: {torch.version.cuda}")
    print(f"cuDNN version: {torch.backends.cudnn.version()}")
    print(f"Number of GPUs: {torch.cuda.device_count()}")
    
    # Get GPU information
    for i in range(torch.cuda.device_count()):
        print(f"\nGPU {i}:")
        print(f"  Name: {torch.cuda.get_device_name(i)}")
        print(f"  Memory: {torch.cuda.get_device_properties(i).total_memory / 1024**3:.2f} GB")
        print(f"  Compute Capability: {torch.cuda.get_device_properties(i).major}.{torch.cuda.get_device_properties(i).minor}")
    
    # Test GPU computation
    print("\n" + "=" * 50)
    print("Testing GPU Computation")
    print("=" * 50)
    
    # Create tensors on GPU
    device = torch.device("cuda:0")
    print(f"\nUsing device: {device}")
    
    # Test 1: Simple tensor operations
    print("\nTest 1: Simple tensor operations on GPU")
    x = torch.randn(1000, 1000).to(device)
    y = torch.randn(1000, 1000).to(device)
    z = torch.matmul(x, y)
    print(f"✓ Matrix multiplication successful: {z.shape}")
    print(f"  Result sample: {z[0, 0].item():.4f}")
    
    # Test 2: Performance comparison (CPU vs GPU)
    print("\nTest 2: Performance comparison (CPU vs GPU)")
    
    # CPU test
    x_cpu = torch.randn(5000, 5000)
    y_cpu = torch.randn(5000, 5000)
    start_time = time.time()
    z_cpu = torch.matmul(x_cpu, y_cpu)
    cpu_time = time.time() - start_time
    print(f"  CPU time: {cpu_time:.4f} seconds")
    
    # GPU test
    x_gpu = torch.randn(5000, 5000).to(device)
    y_gpu = torch.randn(5000, 5000).to(device)
    torch.cuda.synchronize()  # Wait for GPU operations to complete
    start_time = time.time()
    z_gpu = torch.matmul(x_gpu, y_gpu)
    torch.cuda.synchronize()
    gpu_time = time.time() - start_time
    print(f"  GPU time: {gpu_time:.4f} seconds")
    print(f"  Speedup: {cpu_time / gpu_time:.2f}x faster on GPU")
    
    # Test 3: Memory allocation
    print("\nTest 3: GPU Memory Information")
    print(f"  Allocated: {torch.cuda.memory_allocated(0) / 1024**2:.2f} MB")
    print(f"  Reserved: {torch.cuda.memory_reserved(0) / 1024**2:.2f} MB")
    
    print("\n" + "=" * 50)
    print("✓ All GPU tests passed successfully!")
    print("=" * 50)
    
else:
    print("\n⚠ Warning: CUDA is not available!")
    print("  PyTorch is installed but GPU support is not enabled.")
    print("  Make sure you have:")
    print("  1. A compatible NVIDIA GPU")
    print("  2. CUDA drivers installed")
    print("  3. PyTorch with CUDA support installed")
    print("\n  To install PyTorch with CUDA, visit:")
    print("  https://pytorch.org/get-started/locally/")
