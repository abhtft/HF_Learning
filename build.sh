# create venv (recommended)
python -m venv venv && source venv/bin/activate

# install core libs 
#space installing also works
pip install transformers datasets accelerate evaluate


python.exe -m pip install --upgrade pip

# optional for tokenizers speed and more backends:
pip install "huggingface-hub[simple]" tokenizers


#fixing the version

Name: transformers
Version: 4.57.3
Summary: State-of-the-art Machine Learning for JAX, PyTorch and TensorFlow
Home-page: https://github.com/huggingface/transformers
Author: The Hugging Face team (past and future) with the help of all our contributors (https://github.com/huggingface/transformers/graphs/contributors)
Author-email: transformers@huggingface.co
License: Apache 2.0 License
requires-python: >=3.8.0

##

(venv) D:\Github_Codes\Huggingface>pip show torch
Name: torch
Version: 2.9.1+cu130
Summary: Tensors and Dynamic neural networks in Python with strong GPU acceleration
Home-page: https://pytorch.org
Author: 
Author-email: PyTorch Team <packages@pytorch.org>
License: BSD-3-Clause
Location: D:\Github_Codes\Huggingface\venv\Lib\site-packages
Requires: filelock, fsspec, jinja2, networkx, setuptools, sympy, typing-extensions
Required-by: accelerate, torchaudio, torchvision



Location: D:\Github_Codes\Huggingface\venv\Lib\site-packages


python app.py


PyTorch is a heavy dependency (~800 MB with CUDA)
#


#mo

#cuda13.1 is installe

hf auth login

# (venv) D:\Github_Codes\Huggingface>

#https://github.com/abhtft/HF_Learning.git

venv\Scripts\activate

python torch_test.py

python TorchVision_test.py

#basic testing of HF
python Learnings/text_generation_practice.py

python Learnings/Image_Model_v1.py #no inferencing right now

python Learnings/text_infer.py


python Learnings/image_down_V1.py

python Learnings/LLama_connect.py

llama_v1

python Learnings/llama_v1.py


