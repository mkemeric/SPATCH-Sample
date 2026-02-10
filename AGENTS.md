# AGENTS.md

This file provides guidance to WARP (warp.dev) when working with code in this repository.

## Project Overview

SPATCH (SPAtial Transcriptomics resource for subCellular and High-throughput platforms) is a benchmarking project for spatial transcriptomics technologies with subcellular resolution. The codebase provides analysis pipelines for comparing multiple ST platforms (Xenium, CosMx/Nanostring, Stereo-seq, Visium HD) and integrating with CODEX spatial proteomics.

Data website: https://spatch.pku-genomics.org

## Running Scripts

Scripts are standalone Python/R analysis modules, not a unified package. Run individual scripts:
```bash
python analysis/<script>.py
```

Scripts contain hardcoded data paths (e.g., `/home/renpf/benchmark/`) that must be modified for local use.

## Key Dependencies

**Python:**
- scanpy, anndata - core single-cell/spatial data structures (h5ad format)
- SimpleITK - image registration
- opencv-python (cv2) - image processing and tissue masking
- geopandas, shapely - spatial geometry operations
- squidpy - spatial neighborhood analysis
- scvi-tools - variational inference models (SCVI)
- cellcharter - spatial clustering
- scArches (sca) - trVAE models
- tifffile - TIFF image I/O

**Annotation tools:** tangram, tacco, celltypist, Spoint, Selina

**R:** Seurat, DoubletFinder (doublet removal)

## Architecture

All analysis scripts are in `analysis/` and follow a numbered pipeline:

1. **Data Loading (1_load_data.py):** Platform-specific loaders returning AnnData objects with `obsm['spatial']` coordinates. Key functions: `load_xenium()`, `load_hd()`, `load_nanostring()`, `load_codex()`, `load_stereo_cell_bin()`, `load_hd_cell_bin()`

2. **Resolution Binning (2_8um_bin.py):** Standardizes all platforms to 8µm resolution. Uses `dapi_mask()` for tissue boundary detection via Otsu thresholding.

3. **Image Registration (3_registeration.py):** Aligns ST data to CODEX using landmark-based SimpleITK registration with Mattes Mutual Information. Key flow: `register()` → `apply_transform_to_codex()` → `apply_transform_to_scanpy()`

4. **ST-CODEX Correlation (5_correlation_with_codex.py):** Compares gene expression with protein expression across spatial grids using `bin_adata()` for multi-resolution analysis.

5. **Clustering & Annotation (7_cluster.py, 9_st_annotation.py):** Standard scanpy pipeline (normalize → log1p → PCA → neighbors → leiden). Annotation uses ensemble voting across multiple tools.

6. **Spatial Clustering (10_spatial_cluster.py):** Uses cellcharter for spatial domain identification with automatic k selection via `ClusterAutoK`.

## Data Conventions

- All spatial data stored as AnnData objects (.h5ad)
- Spatial coordinates in `adata.obsm['spatial']` (typically in µm)
- Common coordinate keys: `'spatial'`, `'codex_registered'`, `'tissue_cut'`
- Cell/bin filtering tracked in `adata.obs['codex_common']`, `adata.obs['tissue_cut']`
- Raw counts preserved in `adata.layers['counts']` before normalization

## Platform-Specific Notes

- **Xenium:** Uses `cell_feature_matrix.h5` and `cells.csv.gz`
- **Visium HD:** Resolution determined by path (002/008/016 µm), uses parquet for tissue positions
- **CosMx/Nanostring:** Requires coordinate flipping for registration (`np.flip(mv_img, axis=0)`)
- **Stereo-seq:** Uses GEF format, requires separate tissue mask TIF
- **CODEX:** QuPath output TSV files, protein markers mapped to cell types via `major_type` dict

## Running on Jupyter Containers

See `SETUP.md` for detailed instructions. Quick start:

```python
# Cell 1: Install dependencies
!pip install -r requirements.txt

# Cell 2: Load imports (see SETUP.md for full list)
import scanpy as sc
import numpy as np
# ... etc

# Cell 3: Load SPATCH functions
%run analysis/1_load_data.py
```

## Project Files

- `requirements.txt` - Python dependencies
- `setup.py` - Package installation
- `.env` - Environment configuration template
- `SETUP.md` - Detailed setup instructions
- `notebooks/getting_started.ipynb` - Interactive tutorial
