# SPATCH Setup Guide

Instructions for running SPATCH on an existing Jupyter container with Python 3.8+ and pip.

## Quick Start (3 Steps)

### Step 1: Install Dependencies

Run this in the **first cell** of your notebook:

```python
# Install all dependencies (takes 5-10 minutes)
!pip install -r requirements.txt
```

Or if requirements.txt isn't in your working directory:

```python
# Clone the repo and install
!git clone https://github.com/zenglab-pku/SPATCH.git
!pip install -r SPATCH/requirements.txt
```

### Step 2: Load Imports

Run this cell to set up all required libraries:

```python
# Core scientific computing
import numpy as np
import pandas as pd
from scipy.sparse import csr_matrix
from scipy import sparse
import matplotlib.pyplot as plt

# Single-cell and spatial transcriptomics
import scanpy as sc
import anndata
from anndata import AnnData
import squidpy as sq

# Image processing
import cv2
import SimpleITK as sitk
import tifffile
from skimage import io

# Geospatial
import geopandas as gpd
from shapely.geometry import Polygon, Point

# Machine learning
from sklearn.metrics import silhouette_score
from sklearn.neighbors import NearestNeighbors

# File I/O
import h5py
import json
import xmltodict
from pathlib import Path

# Utilities
import os
import glob
from functools import reduce
from collections import Counter
from typing import Any

# Scanpy settings
sc.settings.verbosity = 3

print("✓ All imports ready!")
```

### Step 3: Load SPATCH Functions

```python
# Option A: If you cloned the repo
%run SPATCH/analysis/1_load_data.py
%run SPATCH/analysis/2_8um_bin.py
%run SPATCH/analysis/3_registeration.py
%run SPATCH/analysis/7_cluster.py

# Option B: Copy functions directly (see below)
```

---

## Complete Setup Cell (Copy-Paste Ready)

Copy this entire block into your first notebook cell:

```python
#==============================================================================
# SPATCH SETUP - Run this cell first
#==============================================================================

# Install dependencies (comment out after first run)
!pip install -q numpy pandas scipy matplotlib seaborn scanpy anndata squidpy \
    opencv-python-headless SimpleITK tifffile scikit-image Pillow \
    geopandas shapely scikit-learn h5py pyarrow xmltodict

# Imports
import numpy as np
import pandas as pd
from scipy.sparse import csr_matrix
from scipy import sparse
import matplotlib.pyplot as plt
import scanpy as sc
import anndata
from anndata import AnnData
import squidpy as sq
import cv2
import SimpleITK as sitk
import tifffile
from skimage import io
import geopandas as gpd
from shapely.geometry import Polygon, Point
from sklearn.metrics import silhouette_score
from sklearn.neighbors import NearestNeighbors
import h5py
import json
import xmltodict
from pathlib import Path
import os
import glob
from functools import reduce
from collections import Counter
from typing import Any

sc.settings.verbosity = 3
print("✓ SPATCH environment ready!")
```

---

## Key Functions Reference

After setup, these functions are available:

### Data Loading (1_load_data.py)

```python
# Load 10x Xenium data
adata = load_xenium("/path/to/xenium/data")

# Load Visium HD data (8µm resolution)
adata = load_hd("/path/to/hd/square_008um/")

# Load Nanostring CosMx data
adata = load_nanostring("/path/to/cosmx/data")

# Load CODEX proteomics data
adata = load_codex("/path/to/codex/data")
```

### Resolution Binning (2_8um_bin.py)

```python
# Bin Xenium transcripts to 8µm resolution
adata_binned = xenium_8um_bin(transcripts_df, tissue, resolution, platform)

# Bin CosMx transcripts to 8µm resolution  
adata_binned = nano_8um_bin(transcripts_df, tissue, resolution, platform)

# Generate tissue mask from DAPI image
mask = dapi_mask(dapi_image, kernel_width=500)

# Extract data within tissue region
adata = tissue_extraction(adata, 'spatial', mask)
```

### Clustering (7_cluster.py)

```python
# Standard clustering pipeline
def cluster(adata):
    adata.layers["counts"] = adata.X.copy()
    sc.pp.normalize_total(adata)
    sc.pp.log1p(adata)
    sc.pp.highly_variable_genes(adata, n_top_genes=int(adata.shape[1]/10), flavor='seurat')
    sc.tl.pca(adata, n_comps=30)
    sc.pp.neighbors(adata)
    sc.tl.umap(adata)
    sc.tl.leiden(adata)
    return adata
```

### Image Registration (3_registeration.py)

```python
# Register ST image to CODEX
fix_img, transform = register(fix_img, mv_img, fix_res, codex_res, landmark_path, niter, platform)

# Apply transform to coordinates
transformed_coords = apply_transform_to_scanpy(adata, 'spatial', transform, landmarks)
```

---

## Data Download

Download data from the SPATCH portal: **https://spatch.pku-genomics.org**

Available datasets:
- **Tissues**: COAD (colon), HCC (liver), OV (ovarian)
- **Platforms**: Xenium 5K, CosMx 6K, Stereo-seq v1.3, Visium HD
- **Reference**: CODEX proteomics, scRNA-seq

---

## Troubleshooting

### Package Conflicts

If you get version conflicts, install core packages first:

```python
!pip install numpy==1.24.0 pandas==2.0.0 scanpy==1.9.6
```

### Missing System Libraries (for geopandas/SimpleITK)

If on a minimal container, you may need:

```python
# On Debian/Ubuntu-based containers
!apt-get update && apt-get install -y libgdal-dev libgeos-dev libproj-dev
```

### Memory Issues

For large datasets, increase available memory or process in chunks:

```python
# Load subset of genes
adata = adata[:, adata.var_names[:1000]]
```

---

## Citation

If you use SPATCH, please cite:

> Ren P, et al. Systematic Benchmarking of High-Throughput Subcellular Spatial Transcriptomics Platforms Across Human Tumors. *Nature Communications*. 2025. https://doi.org/10.1038/s41467-025-64292-3
