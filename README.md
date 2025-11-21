# Quantum Well States (QWS) Simulation in Pb/Ag Nanostructures

**Author:** Pablo García Cristóbal  
**Context:** Research Internship at [Institut Jean Larmour (IJL)](https://ijl.univ-lorraine.fr/), Nancy, France.

## Project Overview

This repository contains a Python-based simulation engine developed to model **Quantum Well States (QWS)** in ultrathin Lead (Pb) films grown on Silver (Ag) [111] substrates. 

Using the **Phase Accumulation Model (PAM)**, the code calculates the theoretical Density of States (DOS) and compares it against experimental Scanning Tunneling Spectroscopy (STS) data to determine local film thickness with atomic precision.

### Key Features
- **Physics Engine:** Implements the Bohr-Sommerfeld quantization rule, accounting for energy-dependent phase shifts at the Pb/Vacuum and Pb/Ag interfaces.
- **Cryogenic Correction:** Adjusts lattice parameters to simulate conditions at **5 K** (liquid helium temperature), crucial for matching high-resolution STS data.
- **Data Analysis:** Automates the processing of experimental tunneling conductance curves (normalization, smoothing, unit conversion).
- **Visualization:** Generates comparative plots between theoretical models and experimental spectroscopy.

## Repository Structure

- `src/`: Contains the source code.
  - `physics_model.py`: The core physics class implementing the PAM equations, reflectivity, and phase shifts.
  - `analysis.py`: The main script that loads data, runs the simulation, and generates comparison plots.
- `Stage_projet_rapport.pdf`: **Full Internship Report** detailing the physical theory, methodology, and scientific conclusions.
- `requirements.txt`: List of Python dependencies.

## Results

The simulation successfully reproduces the experimental QWS peaks observed in STS measurements. By fitting the theoretical model to the data, we determined the local thickness of Pb islands ranging from **6 to 21 Monolayers (ML)**.

*Detailed results and figures can be found in the [Stage_projet_rapport.pdf](Stage_projet_rapport.pdf).*

## Note on Data Availability

**The raw experimental STS data (`.txt` files) used in this analysis belongs to the Institut Jean Larmour and is not included in this public repository for confidentiality reasons.** The code in `src/analysis.py` includes robust error handling to demonstrate the logic and structure even without the raw data files.

## Installation & Usage

To run the simulation engine:

1. Clone the repository:
   ```bash
   git clone [https://github.com/pablo-garcia-phys/electron-confinement-simulation.git](https://github.com/pablo-garcia-phys/electron-confinement-simulation.git)

2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   
3. Run the analysis script:
   ```bash
   python src/analysis.py
