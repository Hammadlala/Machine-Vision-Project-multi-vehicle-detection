# Setup Instructions

## 1. Prerequisites

Install the following:

- [Git](https://git-scm.com/downloads)
- [Miniconda](https://www.anaconda.com/docs/getting-started/miniconda/main)
- [Visual Studio Code](https://code.visualstudio.com/) (recommended)
- NVIDIA GPU with compatible drivers (recommended)

## 2. Clone the Repository

Open PowerShell and navigate to your preferred working directory.

```powershell
git clone YOUR_GITHUB_REPOSITORY_URL
cd MVproject
```

Replace `YOUR_GITHUB_REPOSITORY_URL` with the repository URL.

## 3. Create the Conda Environment

Create a project-local environment:

```powershell
conda create --prefix .conda python=3.12 -y
```

Activate it:

```powershell
conda activate .\.conda
```

Verify the Python version:

```powershell
python --version
```

## 4. Install Dependencies

Install PyTorch with CUDA 12.4 support:

```powershell
pip install torch==2.6.0 torchvision==0.21.0 --index-url https://download.pytorch.org/whl/cu124
```

Install Ultralytics and OpenCV:

```powershell
pip install ultralytics opencv-python
```

Install the additional dependencies required by the project and 3LC starter kit, including the compatible 3LC SDK and `tlc_ultralytics` package.

Complete the 3LC authentication setup:

```powershell
3lc login
```

## 5. Set Up the Dataset

The dataset is not included in the GitHub repository.

Obtain the competition dataset separately and extract it into:

```text
3-lc-multi-vehicle-detection-challenge/
└── multi-vehicle_kaggle_competition_starter_kit_files/
    └── data/
        ├── train/
        │   ├── images/
        │   └── labels/
        ├── val/
        │   ├── images/
        │   └── labels/
        └── test/
            └── images/
```

Do not rename the dataset directories.

## 6. Check Configuration

Open `config.yaml` and verify that the dataset paths, 3LC table names, and model settings are correct.

The default configuration expects the dataset to be located in the directory structure shown above.

Check that the model checkpoint path points to the intended weights file if you want to run prediction using an existing trained model.

## 7. Verify the Environment

Check PyTorch and GPU availability:

```powershell
python -c "import torch; print('PyTorch:', torch.__version__); print('CUDA available:', torch.cuda.is_available()); print('GPU:', torch.cuda.get_device_name(0) if torch.cuda.is_available() else 'Not detected')"
```

Run the environment verification script:

```powershell
python verify_setup.py
```

Resolve any missing dependencies before proceeding.

## 8. Register the Dataset with 3LC

After completing the dataset and 3LC setup, run:

```powershell
python register_tables.py
```

This registers the training and validation splits with 3LC.

The test images remain on disk and are used directly for prediction.