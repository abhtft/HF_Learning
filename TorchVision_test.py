import torch
import torch.nn as nn#most primary ann architecture
import torch.optim as optim
import torch.nn.functional as F
from torch.utils.data import DataLoader
import torchvision
import torchvision.transforms as transforms
import time
import numpy as np

print("=" * 70)
print("CNN Performance Test: CPU vs GPU on Colored Image Dataset")
print("=" * 70)

#CIFAR 10 Dataset

#SME is compatible with GPU


# Try to import rtx50-compat if available (for RTX 50 series GPU support)
try:
    import rtx50_compat  # type: ignore # noqa: F401
    print("✓ rtx50-compat package detected - enabling RTX 50 series compatibility")
except ImportError:
    pass

# Check device availability
device_cpu = torch.device("cpu")
device_gpu = torch.device("cuda:0" if torch.cuda.is_available() else "cpu")

print(f"\nPyTorch version: {torch.__version__}")
print(f"CUDA available: {torch.cuda.is_available()}")


# Function to test if GPU is actually usable (not just detected)
def is_gpu_usable():
    """Test if GPU can actually execute operations"""
    if not torch.cuda.is_available():
        return False, "CUDA not available"
    try:
        # Try a simple operation on GPU
        test_tensor = torch.randn(10, 10).to(device_gpu)
        result = torch.matmul(test_tensor, test_tensor)
        torch.cuda.synchronize()
        return True, "GPU is usable"
    except RuntimeError as e:
        error_msg = str(e)
        if "no kernel image" in error_msg or "not compatible" in error_msg:
            return False, f"GPU incompatible: {error_msg}"
        raise
    except Exception as e:
        return False, f"GPU test failed: {str(e)}"

gpu_usable, gpu_status = is_gpu_usable()



if torch.cuda.is_available():
    gpu_name = torch.cuda.get_device_name(0)
    gpu_memory = torch.cuda.get_device_properties(0).total_memory / 1024**3
    compute_major = torch.cuda.get_device_properties(0).major
    compute_minor = torch.cuda.get_device_properties(0).minor
    compute_cap = f"sm_{compute_major}{compute_minor}"
    
    print(f"GPU: {gpu_name}")
    print(f"GPU Memory: {gpu_memory:.2f} GB")
    print(f"Compute Capability: {compute_cap}")
    
    if not gpu_usable:
        print(f"\n⚠ WARNING: {gpu_status}")
        if compute_major >= 12:  # RTX 50 series (sm_120+)
            print("\n" + "=" * 70)
            print("SOLUTION: Install PyTorch with RTX 50 series support")
            print("=" * 70)
            print("\nOption 1: Install PyTorch 2.8.0+ with CUDA 12.8:")
            print("  pip install torch==2.8.0 torchvision --index-url https://download.pytorch.org/whl/cu128")
            print("\nOption 2: Install RTX 50 compatibility package:")
            print("  pip install rtx50-compat")
            print("  (Then import it before torch: import rtx50_compat)")
            print("\nOption 3: Try PyTorch nightly with CUDA 13.0:")
            print("  pip install --pre torch torchvision --index-url https://download.pytorch.org/whl/nightly/cu130")
            print("\n" + "=" * 70)
            print("Running CPU-only test for now...")
            print("=" * 70)
            device_gpu = device_cpu  # Fallback to CPU
        else:
            print("  GPU tests will be skipped. Running CPU-only comparison.")
            device_gpu = device_cpu
    else:
        print("✓ GPU is compatible and ready to use!")
else:
    print("⚠ Warning: CUDA not available. GPU test will be skipped.")
    gpu_usable = False

print("\n" + "=" * 70)


# Define CNN Model for CIFAR-10 (3-channel colored images)


class SimpleCNN(nn.Module):
    def __init__(self, num_classes=10):
        super(SimpleCNN, self).__init__()
        # Input: 3x32x32 (CIFAR-10)
        self.conv1 = nn.Conv2d(3, 32, kernel_size=3, padding=1)
        self.bn1 = nn.BatchNorm2d(32)
        self.conv2 = nn.Conv2d(32, 64, kernel_size=3, padding=1)
        self.bn2 = nn.BatchNorm2d(64)
        self.conv3 = nn.Conv2d(64, 128, kernel_size=3, padding=1)
        self.bn3 = nn.BatchNorm2d(128)
        
        # Pooling
        self.pool = nn.MaxPool2d(2, 2)
        
        # Fully connected layers
        self.fc1 = nn.Linear(128 * 4 * 4, 512)
        self.fc2 = nn.Linear(512, 256)
        self.fc3 = nn.Linear(256, num_classes)
        self.dropout = nn.Dropout(0.5)
        
    def forward(self, x):
        # Conv block 1
        x = self.pool(F.relu(self.bn1(self.conv1(x))))
        # Conv block 2
        x = self.pool(F.relu(self.bn2(self.conv2(x))))
        # Conv block 3
        x = self.pool(F.relu(self.bn3(self.conv3(x))))
        
        # Flatten
        x = x.view(-1, 128 * 4 * 4)
        
        # Fully connected layers
        x = F.relu(self.fc1(x))
        x = self.dropout(x)
        x = F.relu(self.fc2(x))
        x = self.dropout(x)
        x = self.fc3(x)
        return x


#data preprocessign and augementation.

# Data loading function
def get_data_loaders(batch_size=128, num_workers=2):
    """Load CIFAR-10 dataset with data augmentation"""
    
    transform_train = transforms.Compose([
        transforms.RandomHorizontalFlip(),
        transforms.RandomCrop(32, padding=4),
        transforms.ToTensor(),
        transforms.Normalize((0.4914, 0.4822, 0.4465), (0.2023, 0.1994, 0.2010))
    ])
    
    transform_test = transforms.Compose([
        transforms.ToTensor(),
        transforms.Normalize((0.4914, 0.4822, 0.4465), (0.2023, 0.1994, 0.2010))
    ])
    
    trainset = torchvision.datasets.CIFAR10(
        root='./data', train=True, download=True, transform=transform_train
    )
    trainloader = DataLoader(
        trainset, batch_size=batch_size, shuffle=True, num_workers=num_workers
    )
    
    testset = torchvision.datasets.CIFAR10(
        root='./data', train=False, download=True, transform=transform_test
    )
    testloader = DataLoader(
        testset, batch_size=batch_size, shuffle=False, num_workers=num_workers
    )
    
    return trainloader, testloader


# Training function
def train_model(model, trainloader, device, num_epochs=10, verbose=True):
    """Train the model and return training time"""
    criterion = nn.CrossEntropyLoss()
    optimizer = optim.Adam(model.parameters(), lr=0.001)
    
    model.train()
    total_time = 0
    total_samples = 0
    
    for epoch in range(num_epochs):
        epoch_start = time.time()
        running_loss = 0.0
        correct = 0
        
        total = 0
        
        for batch_idx, (inputs, labels) in enumerate(trainloader):
            inputs, labels = inputs.to(device), labels.to(device)
            
            # Forward pass
            optimizer.zero_grad()
            outputs = model(inputs)
            loss = criterion(outputs, labels)
            
            # Backward pass
            loss.backward()
            optimizer.step()
            
            # Statistics
            running_loss += loss.item()
            _, predicted = outputs.max(1)
            total += labels.size(0)
            correct += predicted.eq(labels).sum().item()
            total_samples += labels.size(0)
            
            if verbose and batch_idx % 50 == 0:
                print(f'  Batch {batch_idx}/{len(trainloader)}, '
                      f'Loss: {loss.item():.4f}, '
                      f'Acc: {100.*correct/total:.2f}%')
        
        # Synchronize for accurate timing
        if device.type == 'cuda':
            torch.cuda.synchronize()
        
        epoch_time = time.time() - epoch_start
        total_time += epoch_time
        
        if verbose:
            print(f'Epoch {epoch+1}/{num_epochs} completed in {epoch_time:.2f}s, '
                  f'Loss: {running_loss/len(trainloader):.4f}, '
                  f'Accuracy: {100.*correct/total:.2f}%')
    
    avg_time_per_sample = total_time / total_samples if total_samples > 0 else 0
    return total_time, avg_time_per_sample


# Evaluation function
def evaluate_model(model, testloader, device):
    """Evaluate the model on test set"""
    model.eval()
    correct = 0
    total = 0
    
    with torch.no_grad():
        for inputs, labels in testloader:
            inputs, labels = inputs.to(device), labels.to(device)
            outputs = model(inputs)
            _, predicted = outputs.max(1)
            total += labels.size(0)
            correct += predicted.eq(labels).sum().item()
    
    accuracy = 100. * correct / total
    return accuracy


# Main performance comparison
def run_performance_comparison():
    """Run training on both CPU and GPU and compare performance"""
    
    # Use global gpu_usable flag
    global gpu_usable
    
    print("\nLoading CIFAR-10 dataset...")
    print("(This may take a moment on first run as it downloads the dataset)")
    
    # Use smaller batch size for CPU, larger for GPU

    batch_size_cpu = 64
    batch_size_gpu = 256 if gpu_usable else 64
    
    trainloader_cpu, testloader = get_data_loaders(batch_size=batch_size_cpu, num_workers=0)
    trainloader_gpu, _ = get_data_loaders(batch_size=batch_size_gpu, num_workers=2) if gpu_usable else (trainloader_cpu, testloader)
    
    num_epochs = 10
    num_samples = len(trainloader_cpu.dataset) * num_epochs
    
    results = {}
    
    # ========== CPU Training ==========
    print("\n" + "=" * 70)
    print("TRAINING ON CPU")
    print("=" * 70)
    print(f"Batch size: {batch_size_cpu}")
    print(f"Number of epochs: {num_epochs}")
    print(f"Total samples: {num_samples}")
    print("-" * 70)
    
    model_cpu = SimpleCNN(num_classes=10)
    model_cpu = model_cpu.to(device_cpu)
    
    cpu_start = time.time()
    cpu_time, cpu_time_per_sample = train_model(
        model_cpu, trainloader_cpu, device_cpu, num_epochs=num_epochs, verbose=True
    )
    cpu_total_time = time.time() - cpu_start
    
    cpu_accuracy = evaluate_model(model_cpu, testloader, device_cpu)
    
    results['CPU'] = {
        'total_time': cpu_total_time,
        'training_time': cpu_time,
        'time_per_sample': cpu_time_per_sample,
        'accuracy': cpu_accuracy,
        'samples_per_sec': num_samples / cpu_total_time
    }
    
    print(f"\nCPU Results:")
    print(f"  Total time: {cpu_total_time:.2f} seconds")
    print(f"  Training time: {cpu_time:.2f} seconds")
    print(f"  Time per sample: {cpu_time_per_sample*1000:.4f} ms")
    print(f"  Samples per second: {num_samples/cpu_total_time:.2f}")
    print(f"  Test Accuracy: {cpu_accuracy:.2f}%")
    
    # ========== GPU Training ==========
    if gpu_usable:
        print("\n" + "=" * 70)
        print("TRAINING ON GPU")
        print("=" * 70)
        print(f"Batch size: {batch_size_gpu}")
        print(f"Number of epochs: {num_epochs}")
        print(f"Total samples: {num_samples}")
        print("-" * 70)
        
        # Clear GPU cache
        torch.cuda.empty_cache()
        
        model_gpu = SimpleCNN(num_classes=10)
        model_gpu = model_gpu.to(device_gpu)
        
        # Warmup run (GPU needs warmup for accurate timing)
        print("Warming up GPU...")
        try:
            for _ in range(5):
                dummy_input = torch.randn(batch_size_gpu, 3, 32, 32).to(device_gpu)
                _ = model_gpu(dummy_input)
            torch.cuda.synchronize()
        except RuntimeError as e:
            if "no kernel image" in str(e) or "not compatible" in str(e):
                print(f"\n⚠ GPU compatibility error during warmup: {e}")
                print("Falling back to CPU-only mode.")
                print("\n⚠ GPU not usable. Skipping GPU comparison.")
                print("\n" + "=" * 70)
                print("Test completed (CPU only)!")
                print("=" * 70)
                return results
            raise
        
        gpu_start = time.time()
        gpu_time, gpu_time_per_sample = train_model(
            model_gpu, trainloader_gpu, device_gpu, num_epochs=num_epochs, verbose=True
        )
        torch.cuda.synchronize()
        gpu_total_time = time.time() - gpu_start
        
        gpu_accuracy = evaluate_model(model_gpu, testloader, device_gpu)
        
        results['GPU'] = {
            'total_time': gpu_total_time,
            'training_time': gpu_time,
            'time_per_sample': gpu_time_per_sample,
            'accuracy': gpu_accuracy,
            'samples_per_sec': num_samples / gpu_total_time
        }
        
        print(f"\nGPU Results:")
        print(f"  Total time: {gpu_total_time:.2f} seconds")
        print(f"  Training time: {gpu_time:.2f} seconds")
        print(f"  Time per sample: {gpu_time_per_sample*1000:.4f} ms")
        print(f"  Samples per second: {num_samples/gpu_total_time:.2f}")
        print(f"  Test Accuracy: {gpu_accuracy:.2f}%")
        
        # ========== Comparison ==========
        print("\n" + "=" * 70)
        print("PERFORMANCE COMPARISON")
        print("=" * 70)
        
        speedup = cpu_total_time / gpu_total_time
        throughput_speedup = results['GPU']['samples_per_sec'] / results['CPU']['samples_per_sec']
        
        print(f"\nSpeedup Metrics:")
        print(f"  Total Time Speedup: {speedup:.2f}x faster on GPU")
        print(f"  Throughput Speedup: {throughput_speedup:.2f}x faster on GPU")
        print(f"  Time Saved: {cpu_total_time - gpu_total_time:.2f} seconds ({((cpu_total_time - gpu_total_time)/cpu_total_time)*100:.1f}% reduction)")
        
        print(f"\nDetailed Comparison:")
        print(f"{'Metric':<25} {'CPU':<15} {'GPU':<15} {'Ratio':<10}")
        print("-" * 70)
        print(f"{'Total Time (s)':<25} {cpu_total_time:<15.2f} {gpu_total_time:<15.2f} {speedup:<10.2f}x")
        print(f"{'Samples/sec':<25} {results['CPU']['samples_per_sec']:<15.2f} {results['GPU']['samples_per_sec']:<15.2f} {throughput_speedup:<10.2f}x")
        print(f"{'Time per sample (ms)':<25} {cpu_time_per_sample*1000:<15.4f} {gpu_time_per_sample*1000:<15.4f} {cpu_time_per_sample/gpu_time_per_sample:<10.2f}x")
        print(f"{'Test Accuracy (%)':<25} {cpu_accuracy:<15.2f} {gpu_accuracy:<15.2f} {'N/A':<10}")
        
        print(f"\nGPU Memory Usage:")
        print(f"  Allocated: {torch.cuda.memory_allocated(0) / 1024**2:.2f} MB")
        print(f"  Reserved: {torch.cuda.memory_reserved(0) / 1024**2:.2f} MB")
        
    else:
        print("\n⚠ GPU not available. Skipping GPU comparison.")
    
    print("\n" + "=" * 70)
    print("Test completed!")
    print("=" * 70)
    
    return results


if __name__ == "__main__":
    try:
        results = run_performance_comparison()
    except KeyboardInterrupt:
        print("\n\nTest interrupted by user.")
    except Exception as e:
        print(f"\n\nError occurred: {e}")
        import traceback
        traceback.print_exc()

