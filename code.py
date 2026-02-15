# ==============================================================================
# CELL 1: HARD RESET & RESTORE (Fixed Paths + Fixed Architecture)
# ==============================================================================
import os
import sys

# 1. MOVE TO SAFE GROUND & CLEANUP
# We move to /kaggle/working first so we don't delete the dir we are in.
os.chdir('/kaggle/working')
print(f"--> Current Dir: {os.getcwd()}")

print("--> Wiping old files...")
!rm -rf TransStego dataset data
!rm -rf TransStego_Checkpoints

# 2. SETUP DIRS
!mkdir -p TransStego_Checkpoints
!mkdir -p TransStego/data

# 3. INSTALL DEPENDENCIES
print("--> Installing libraries...")
!pip install -q "numpy==1.26.4" Pillow opencv-python-headless timm lpips matplotlib torchgeometry kornia bchlib einops PyYAML easydict torchmetrics seaborn pandas scikit-learn thop

# 4. CLONE REPO
print("--> Cloning Repo...")
!export GIT_LFS_SKIP_SMUDGE=1 && git clone

# 5. ENTER REPO
os.chdir('/kaggle/working/TransStego')
print(f"--> Moved into: {os.getcwd()}")

print("--> Rewriting code files with SOTA Architecture...")



# FURTHER CODE CANNOT BE DISPALYED PUBLICLY DUE TO PRIVACY CONCERNS AS THIS MODEL IS NOT OUT YET OFFICIALY.
