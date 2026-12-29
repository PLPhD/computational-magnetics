# Execution environment

The provided environment is a suggested Conda specification for Linux and the DOLFINx 0.8 API family. The notebook metadata identifies a Python 3.10.19 kernel. Saved output identifies Gmsh 4.15.0. Other exact package/build versions must be captured from the working simulation environment before treating it as a numerical reproduction lockfile.

The notebook requires:

- the Gmsh command-line executable on PATH;
- the FEniCSx stack (DOLFINx, Basix, UFL, FFCx) with PETSc and MPI;
- PETSc configured with the MUMPS direct solver;
- ADIOS2/VTX support in DOLFINx, with the BP4 engine;
- a working compiler for FFCx just-in-time compilation;
- Python libraries listed in the environment specification.

Run in one MPI rank. JAX is configured for CPU and double-precision computations in the notebook.

From the already working original Conda environment, capture the exact installed builds:

```bash
conda list --explicit > environments/conda-linux-64.lock
conda env export --no-builds | sed '/^prefix:/d' > environments/environment-observed.yml
```

Review the exports for private channels, access tokens and machine-specific paths before committing. An explicit Conda lockfile is platform-specific. On compatible Linux systems it can be used to recreate the recorded builds.

The suggested environment has not been solved or exercised against the full simulation by the repository-preparation process. Use the existing verified research environment to produce the lockfile above, especially if package versions or compiled dependencies differ.
