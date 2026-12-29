# Computational Magnetics

Research-oriented computational magnetics software for reproducible nonlinear finite-element modelling of magnetic components using Python, FEniCSx, Gmsh and PETSc. The repository is intended to grow into a reusable research platform for electromagnetic simulation and reduced-order modelling.

## Current scope

The initial notebook, [`FEM_current_sweep.ipynb`](FEM_current_sweep.ipynb), implements a two-dimensional, nonlinear magnetostatic current sweep for an E65/32/27 magnetic component with a 3C94 ferrite core.

- Shape-constrained B-spline approximation of differential permeability with a physical high-field saturation tail, followed by generation of a constitutive lookup representation.
- Second-order Lagrange approximation of the out-of-plane magnetic vector potential and discontinuous cellwise postprocessing.
- Full Newton iterations with line search and material evaluation at quadrature points; the notebook also contains earlier Picard/quasi-Newton formulations for reference.
- Magnetic energy, flux linkage, energy-equivalent inductance and differential inductance calculated from the consistent discrete tangent system.
- Continuation across the current sweep, convergence diagnostics and export of converged snapshots for subsequent reduced-order modelling.

The current implementation uses a single-valued magnetisation characteristic. It does not simulate dynamic hysteresis, magnetic power losses or thermal phenomena directly.

## Default case

| Parameter | Value in the notebook |
| --- | --- |
| Geometry | E65/32/27 |
| Core material | 3C94 |
| Material dataset | `25C.csv` |
| Model dimension | 2D |
| Extrusion depth | 27.1 mm |
| Winding turns | 10 |
| Current samples | 61: 0.1 A, then 0.5 A to 30.0 A in 0.5 A steps |
| Primary finite-element space | Lagrange P2 |
| Material quadrature degree | 4 |
| MPI ranks | 1 |

The saved notebook output records a successful run of all 61 nonlinear bias cases and all 61 differential-inductance calculations. This is the recorded result of the supplied notebook, not a guarantee of convergence for other geometries or material datasets.

## Installation

The notebook is designed for a Linux environment with FEniCSx, PETSc (including the MUMPS direct solver), MPI, Gmsh, ADIOS2 and the Python scientific stack.

A suggested Conda environment is provided in [`environments/environment.yml`](environments/environment.yml). It targets Python 3.10 and the DOLFINx 0.8 API family; it is a reproducibility starting point rather than an exact lockfile of the original execution environment.

```bash
conda env create -f environments/environment.yml
conda activate magnetics-fem
python -m ipykernel install --user --name magnetics-fem --display-name "Magnetics FEM"
jupyter lab
```

Open the notebook and select the **Magnetics FEM** kernel. Run the notebook from the repository root, in order, using a single MPI rank. See [environment notes](environments/README.md) for additional requirements and recording an exact environment.

## Research data and execution

Material characteristics, geometry and reference mesh are distributed separately via the [Zenodo input dataset](https://doi.org/10.5281/zenodo.25751970) (version 1.0.0), not through GitHub. The DOI resolves after dataset publication. See [data access and directory layout](datasets/README.md) for the instructions and the dataset citation.

Download the three dataset archives into a separate local directory (e.g. `zenodo_download/`), then run:

```bash
python scripts/prepare_inputs.py zenodo_download/
```

This verifies the archives and their internal checksums before copying the files. Alternatively, arrange the local input files manually as follows:

```text
computational-magnetics/
├── FEM_current_sweep.ipynb
├── inductor_E65_32_27.geo
├── inductor_E65_32_27.msh
└── data/
    └── 3C94/
        └── 25C.csv
```

The notebook invokes the `gmsh` executable to generate `inductor_E65_32_27.msh` from the geometry. A separately archived mesh provides a reference. To use the archived mesh without regeneration, disable the Gmsh execution line in the mesh setup cell, after copying the mesh into the repository root. Preserve the original downloaded data and its checksum manifest separately.

## Outputs

The notebook writes generated data to `def/` and `results_3C94/inductor_E65_32_27/`. The latter contains:

- a checkpointed batch-summary CSV with physical quantities, convergence flags and timings;
- XDMF/HDF5 series for magnetic vector potential, flux density, relative reluctivity and relative permeability;
- individual case directories with solver histories, status JSON, NumPy coefficient arrays and ADIOS2/VTX field data.

The XDMF temporal coordinate represents **excitation current in amperes**, not physical time. Only converged nonlinear states enter the aggregated field series. Unconverged individual cases may be retained for diagnostics; consult the status flags before using results. Differential-inductance convergence is tracked independently.

Generated simulation results are excluded from Git and will be archived separately when appropriate. Keep the companion HDF5 files with their XDMF descriptors.

## Reproducibility and citation

For any research use, record the Git commit or release and the exact version DOI of the corresponding Zenodo input dataset. The dataset DOI is 10.5281/zenodo.25751970; it is **not** a software DOI. Cite the software using [`CITATION.cff`](CITATION.cff), and cite the input dataset separately.

## Licence

The repository's original software is distributed under the MIT License; see [`LICENSE`](LICENSE). Third-party libraries and external datasets remain subject to their own licences. Data licences are specified in the corresponding Zenodo records.

## Funding

This research was funded by the National Science Centre, Poland (Narodowe Centrum Nauki, NCN), under the MINIATURA 9 scheme, grant no. **2025/09/X/ST7/01886**.
