#!/usr/bin/env python
"""
SPATCH - SPAtial Transcriptomics resource for subCellular and High-throughput platforms

Companion code for benchmarking spatial transcriptomics platforms.
"""

from setuptools import setup, find_packages
from pathlib import Path

# Read the README for long description
this_directory = Path(__file__).parent
long_description = (this_directory / "README.md").read_text(encoding="utf-8")

setup(
    name="spatch",
    version="0.1.0",
    author="Pengfei Ren, Zexian Zeng Lab",
    author_email="",
    description="Spatial Transcriptomics Benchmarking Analysis Tools",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/zenglab-pku/SPATCH",
    project_urls={
        "Data Portal": "https://spatch.pku-genomics.org",
        "Paper": "https://doi.org/10.1038/s41467-025-64292-3",
    },
    packages=find_packages(),
    package_dir={"": "."},
    py_modules=["analysis"],
    python_requires=">=3.8",
    install_requires=[
        "numpy>=1.21.0,<2.0.0",
        "pandas>=1.3.0",
        "scipy>=1.7.0",
        "matplotlib>=3.4.0",
        "seaborn>=0.11.0",
        "scanpy>=1.9.0",
        "anndata>=0.8.0",
        "squidpy>=1.2.0",
        "opencv-python-headless>=4.5.0",
        "SimpleITK>=2.1.0",
        "tifffile>=2021.7.0",
        "scikit-image>=0.19.0",
        "Pillow>=8.0.0",
        "geopandas>=0.10.0",
        "shapely>=1.8.0",
        "scikit-learn>=1.0.0",
        "h5py>=3.0.0",
        "pyarrow>=6.0.0",
        "xmltodict>=0.12.0",
    ],
    extras_require={
        "full": [
            "scvi-tools>=0.20.0",
            "torch>=1.10.0",
            "tangram-sc>=1.0.0",
            "celltypist>=1.0.0",
            "tacco>=0.2.0",
            "cellcharter>=0.2.0",
            "scArches>=0.5.0",
        ],
        "stereo": [
            "stereopy>=0.12.0",
        ],
        "jupyter": [
            "jupyter>=1.0.0",
            "jupyterlab>=3.0.0",
            "ipywidgets>=7.6.0",
        ],
    },
    classifiers=[
        "Development Status :: 4 - Beta",
        "Intended Audience :: Science/Research",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Topic :: Scientific/Engineering :: Bio-Informatics",
    ],
    keywords="spatial-transcriptomics, single-cell, benchmarking, bioinformatics",
)
