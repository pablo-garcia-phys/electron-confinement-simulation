import numpy as np

class PhaseAccumulationModel:
    """
    Physics engine to calculate the Density of States (DOS) 
    using the Phase Accumulation Model (PAM).
    """
    def __init__(self, N_layers, W_s, temp_K=293):
        # Physical Constants
        self.E_u = 3.9        # Upper gap energy (eV)
        self.E_l = -0.4       # Lower gap energy (eV)
        self.kf = 1.592       # Fermi wave vector (A^-1)
        self.Vg = 13.19       # Group velocity (eV * A)
        
        # Lattice parameters
        a_Pb_293 = 4.95       # Lattice constant at 293 K
        alpha = 1.00708       # Thermal expansion coef (to 5K)
        
        if temp_K < 100:
            self.a_Pb = a_Pb_293 / alpha # Low temp correction
        else:
            self.a_Pb = a_Pb_293

        self.t = self.a_Pb * np.sqrt(3) / 3  # Monolayer thickness (A)
        self.N = N_layers
        self.W_s = W_s
        self.d0 = 0.1 # Relaxation parameter (default)

    def _modulator(self, E):
        """Experimental intensity decay modulator"""
        return 1 - 0.15 * E

    def _reflectivity(self, E):
        """Energy-dependent reflectivity"""
        R = 0.8 - 0.1 * E
        # Fabry-Perot Finesse
        f = np.pi * np.sqrt(R) / (1 - R)
        return f

    def _phase_shift(self, E):
        """Calculate total phase shift (Surface + Interface)"""
        # Avoid division by zero near W_s
        with np.errstate(divide='ignore', invalid='ignore'):
            Phi_s = np.pi * np.sqrt(3.4 / (self.W_s - E)) - np.pi
            Phi_i = 2 * np.arcsin(np.sqrt((E - self.E_l) / (self.E_u - self.E_l)))
        return Phi_s + Phi_i

    def calculate_spectrum(self, energy_range=np.linspace(0, 3.9, 500)):
        """Returns Energies and Calculated Intensity (DOS)"""
        k = self.kf + energy_range / self.Vg
        phi = self._phase_shift(energy_range)
        f = self._reflectivity(energy_range)
        mod = self._modulator(energy_range)
        
        # Intensity formula (Fabry-Perot)
        # Added d0 correction term inside the sine argument
        arg = k * (self.N * self.t + self.d0) + phi / 2
        intensity = mod / (1 + (4 * (f**2) / np.pi**2) * np.sin(arg)**2)
        
        return energy_range, intensity