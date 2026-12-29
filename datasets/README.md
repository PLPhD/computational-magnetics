# Research data

This repository contains the simulation code. The required material data, geometry files and reference meshes are distributed through a separate Zenodo dataset.

## Dataset record

| Field | Value |
| --- | --- |
| Title | Input datasets for nonlinear finite-element modelling of an E65/32/27 ferrite inductor |
| Repository | Zenodo |
| Version DOI | 10.5281/zenodo.25751970 |
| Record URL | https://doi.org/10.5281/zenodo.25751970 |

Dataset version: **1.0.0**. The DOI was reserved during preparation and will resolve once the dataset is published. Cite the version-specific DOI used for a simulation.

## Prepare inputs automatically

Download `materials.zip`, `geometries.zip` and `meshes.zip` from the Zenodo record into a separate directory, e.g. `zenodo_download/` at the repository root. From the repository root run:

```bash
python scripts/prepare_inputs.py zenodo_download/
```

The Python standard-library-only script checks the exact archive SHA-256 values for dataset version 1.0.0, verifies the embedded file checksums and copies the original files into their expected locations. It refuses to overwrite different existing files or mix additional material CSVs in the input directory. No download is performed by the script.

## Required inputs for the current notebook

For manual setup, extract the archives and copy the downloaded files to the following paths relative to the repository root (the working directory of the notebook kernel):

| Input | Expected local path | Description |
| --- | --- | --- |
| `geometries.zip → E65_32_27/inductor_E65_32_27.geo` | `inductor_E65_32_27.geo` | Gmsh script for the 2D inductor cross-section |
| `materials.zip → 3C94/25C/BH.csv` | `data/3C94/25C.csv` | Tabulated magnetisation characteristic for the default material |
| `meshes.zip → E65_32_27/inductor_E65_32_27.msh` | `inductor_E65_32_27.msh` | Gmsh MSH4 mesh; optional when the notebook regenerates it |

The geometry and mesh must include the physical groups used by the notebook:

- domain groups: `core`, `winding_left`, `winding_right`, `region`;
- external boundary: `region_boundary`.

The material CSV must contain at least the following columns, with numeric entries and a suitable single-valued magnetisation characteristic:

| Column | Unit | Description |
| --- | --- | --- |
| `H (A/m)` | A/m | Magnetic field strength |
| `B (T)` | T | Magnetic flux density |

The notebook loads **every CSV file** directly inside `data/3C94/` and concatenates the tables. Keep only the intended, compatible input table(s) in this directory; do not mix raw branches, temperatures, permeability tables or codebooks. For the default case, use `25C.csv` alone. Preserve the row ordering supplied for the reference material characteristic.

The material CSV also includes `mu_r_diff` (dimensionless differential relative permeability); the notebook fits its constitutive law using the H and B columns.

## Data integrity

The Zenodo dataset contains a root file manifest and SHA-256 checksums and each archive also contains a manifest and checksum list. For manual setup, verify the downloaded archives with the root checksum list, then verify the extracted files separately from each archive root before copying or renaming files:

```bash
sha256sum -c SHA256SUMS.txt
```

Keep the original archive and manifest together. Do not compare regenerated mesh files with the original checksums unless they are intended to be byte-identical; remeshing may differ across Gmsh versions.

The dataset's metadata and source/licence information are authoritative for the data. The MIT licence in this repository applies to original software, not automatically to external data.

Generated results, including field snapshots and solver diagnostics, are not part of this input dataset.

## Funding

National Science Centre, Poland (NCN), MINIATURA 9, grant no. 2025/09/X/ST7/01886.
