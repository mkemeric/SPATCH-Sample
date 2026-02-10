"""
SPATCH Analysis Module
======================

Utility functions for spatial transcriptomics benchmarking analysis.

Usage in Jupyter:
    # Import standard libraries (required before using SPATCH functions)
    import numpy as np
    import pandas as pd
    import scanpy as sc
    import anndata
    from scipy.sparse import csr_matrix
    import cv2
    import SimpleITK as sitk
    import geopandas as gpd
    from shapely.geometry import Polygon, Point
    import squidpy as sq
    import scvi
    import tifffile
    import matplotlib.pyplot as plt
    from sklearn.metrics import silhouette_score
    from sklearn.neighbors import NearestNeighbors
    from skimage import io
    from functools import reduce
    from collections import Counter
    import os
    import glob
    
    # Then import SPATCH functions
    from analysis.load_data import *
    from analysis.binning import *
    from analysis.registration import *
    # etc.
"""

__version__ = "0.1.0"
__author__ = "Pengfei Ren, Zexian Zeng Lab"

# Standard imports that should be available before using SPATCH functions
REQUIRED_IMPORTS = """
import numpy as np
import pandas as pd
import scanpy as sc
import anndata
from scipy.sparse import csr_matrix
from scipy import sparse
import cv2
import SimpleITK as sitk
import geopandas as gpd
from shapely.geometry import Polygon, Point
import squidpy as sq
import tifffile
import matplotlib.pyplot as plt
from sklearn.metrics import silhouette_score
from sklearn.neighbors import NearestNeighbors
from skimage import io
from functools import reduce
from collections import Counter
import os
import glob
import json
import xmltodict
"""

def setup_imports():
    """
    Execute this in a Jupyter cell to set up all required imports.
    
    Usage:
        exec(setup_imports())
    """
    return REQUIRED_IMPORTS


# Helper to check if all dependencies are available
def check_dependencies():
    """Check if all required packages are installed."""
    required = [
        'numpy', 'pandas', 'scanpy', 'anndata', 'scipy', 
        'cv2', 'SimpleITK', 'geopandas', 'shapely', 'squidpy',
        'tifffile', 'matplotlib', 'sklearn', 'skimage', 'h5py'
    ]
    
    missing = []
    for pkg in required:
        try:
            __import__(pkg)
        except ImportError:
            missing.append(pkg)
    
    if missing:
        print(f"Missing packages: {', '.join(missing)}")
        print(f"Install with: pip install {' '.join(missing)}")
        return False
    
    print("All core dependencies are installed!")
    return True
