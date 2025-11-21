import pandas as pd
import matplotlib.pyplot as plt
import os
from physics_model import PhaseAccumulationModel

# --- 1. ROBUST DATA LOADING FUNCTION ---
def load_and_process(filename):
    """
    Loads STS data, normalizes intensity, and ensures Voltage is in Volts.
    Handles missing files gracefully for public repository demonstration.
    """
    # Construct relative path: Go up one level (..) then into data/
    file_path = os.path.join(os.path.dirname(__file__), '..', 'data', filename)
    
    if not os.path.exists(file_path):
        print(f" WARNING: Data file not found: {filename} (Skipping plot for this file)")
        return None

    try:
        # Read CSV skipping the header row
        df = pd.read_csv(file_path, delim_whitespace=True, names=['V', 'I'], skiprows=1)
        
        # Normalize Intensity (0 to 1)
        if df['I'].max() != 0:
            df['I_norm'] = df['I'] / df['I'].max()
        else:
            df['I_norm'] = df['I']
            
        # Convert mV to V (Heuristic: if values > 10, assume mV)
        if df['V'].max() > 10: 
            df['V'] = df['V'] / 1000
            
        return df
    except Exception as e:
        print(f" Error reading {filename}: {e}")
        return None

# --- 2. EXPERIMENTAL CASES CONFIGURATION ---
# Dictionary defining all study cases. 
# Format: Label, Filename, Number of Layers (N), Work Function (Ws), Relaxation (d0), Plot Offset, Color
cases_region_1 = [
    {'label': 'Positions 1 & 2', 'file': 'sts_20230203_08_curve2_short.txt', 'N': 10, 'Ws': 4.5, 'd0': 0.1, 'offset': 0, 'color': 'lime'},
    {'label': 'Position 3',      'file': 'sts_20230203_08_curve1_short.txt', 'N': 8,  'Ws': 4.8, 'd0': 0.1, 'offset': 1, 'color': 'cyan'},
    {'label': 'Position 4',      'file': 'sts_20230203_08_curve8_short.txt', 'N': 6,  'Ws': 4.8, 'd0': 0.1, 'offset': 2, 'color': 'darkblue'},
]

cases_region_2 = [
    {'label': 'Positions 1, 3 & 4', 'file': 'sts_20230203_05_curve2_short.txt', 'N': 10, 'Ws': 4.5, 'd0': 0.1, 'offset': 0, 'color': 'limegreen'},
    {'label': 'Positions 2 & 5',    'file': 'sts_20230203_05_curve5_short.txt', 'N': 8,  'Ws': 4.8, 'd0': 0.1, 'offset': 1, 'color': 'lightseagreen'},
]

cases_thick_film = [
    {'label': 'Position 4',      'file': 'POLAR_20230207_14_curve5_short.txt', 'N': 21, 'Ws': 4.5, 'd0': 0.3, 'offset': 0, 'color': 'blueviolet'},
    {'label': 'Positions 3 & 6', 'file': 'POLAR_20230207_14_curve4_short.txt', 'N': 19, 'Ws': 4.5, 'd0': 0.3, 'offset': 1, 'color': 'blue'},
    {'label': 'Position 2',      'file': 'POLAR_20230207_14_curve3_short.txt', 'N': 17, 'Ws': 4.5, 'd0': 0.3, 'offset': 2, 'color': 'midnightblue'},
    {'label': 'Positions 1 & 5', 'file': 'POLAR_20230207_14_curve2_short.txt', 'N': 20, 'Ws': 4.5, 'd0': 0.3, 'offset': 3, 'color': 'c'},
]

# Grouping studies for iteration
all_studies = {
    "Region 1 - Thin Film": cases_region_1,
    "Region 2 - Thin Film": cases_region_2,
    "Thick Film (30 min deposition)": cases_thick_film
}

# --- 3. ANALYSIS AND PLOTTING ENGINE ---
for region_name, cases in all_studies.items():
    plt.figure(figsize=(10, 7))
    
    print(f"\n--- Analyzing: {region_name} ---")
    
    for case in cases:
        # A. Load Experimental Data
        df = load_and_process(case['file'])
        
        # B. Calculate Theoretical Model
        # Instantiate physics engine with specific parameters for this case.
        # CRITICAL: temp_K=5 is used to account for lattice contraction at cryogenic temperatures.
        model = PhaseAccumulationModel(N_layers=case['N'], W_s=case['Ws'], temp_K=5)
        
        # Apply specific relaxation parameter
        model.d0 = case['d0'] 
        
        E_theory, I_theory = model.calculate_spectrum()
        
        # C. Plot Experimental Data (with offset)
        offset = case['offset']
        if df is not None:
            plt.plot(df['V'], df['I_norm'] + offset, label=f"Exp: {case['label']} ({case['N']} ML)", color=case['color'], linewidth=1.5)
        
        # D. Plot Theoretical Model (Overlay)
        # Dashed dark red line for theory
        plt.plot(E_theory, I_theory + offset, color='maroon', linestyle='--', linewidth=1, alpha=0.7, label=f"Theory: {case['N']} ML" if df is None else "")
        
        print(f"   -> Processed: {case['label']} (N={case['N']} ML, Ws={case['Ws']} eV, d0={case['d0']})")

    # Formatting the plot
    plt.xlabel('Voltage / Energy (eV)')
    plt.ylabel('Intensity (Normalized + Offset)')
    plt.title(f'Tunneling Conductance & Model Fit: {region_name}')
    
    # Intelligent legend positioning outside the plot
    plt.legend(bbox_to_anchor=(1.05, 1), loc='upper left', borderaxespad=0.)
    plt.tight_layout()
    plt.grid(True, alpha=0.2)
    
    # Optional: Save plot to disk
    # output_filename = f"plot_{region_name.replace(' ', '_').lower()}.png"
    # plt.savefig(output_filename, dpi=300)
    # print(f"   [Saved figure: {output_filename}]")
    
plt.show()