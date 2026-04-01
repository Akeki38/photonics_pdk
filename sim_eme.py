import numpy as np
import matplotlib.pyplot as plt
import tidy3d as td
from gplugins.tidy3d.modes import Waveguide
from pypdk.layers_sin_oc import LAYER  # Your LayerMap file
from pypdk.layer_stack_sin_oc import get_safari_layer_stack  # Your tech file

# 1. SETUP CONSTANTS & MATERIALS
WAVELENGTHS = [1.31, 1.55]  # O-band and C-band
N_SION = 1.505
N_SIN = 1.9963
N_SIO2 = 1.4468

# Safari Breakpoints from your GDSfactory code
SAFARI_WIDTHS = [0.17, 0.3, 0.45, 0.7, 1.0]
SAFARI_LENGTHS = [5.0, 400.0, 350.0, 20.0, 10.0] # tip + 4 taper segments

def run_safari_eme_sim():
    print("🚀 Starting Safari Edge Coupler EME Analysis...")
    
    # Get the physical layers
    stack = get_layer_stack()
    
    results = {}

    for wl in WAVELENGTHS:
        print(f"\n--- Analyzing Wavelength: {wl} µm ---")
        
        # 2. DEFINE EME CELLS
        # We solve the modes at each breakpoint of your multi-segment taper
        waveguides = []
        for w in SAFARI_WIDTHS:
            wg = Waveguide(
                core_width=w,
                wavelength=wl,
                core_thickness=stack.layers["core"].thickness,
                core_material=N_SIN,
                clad_material=N_SION,  # Surrounding the core
                box_material=N_SIO2,
                num_modes=4,           # Capture higher order coupling
            )
            waveguides.append(wg)

        # 3. CALCULATE SEGMENT OVERLAPS
        # This manually performs the EME propagation math
        transmissions = []
        for i in range(len(waveguides) - 1):
            overlap = waveguides[i].overlap(waveguides[i+1])
            # Power transfer: |<mode_i|mode_i+1>|^2
            p_transfer = np.abs(overlap[0,0])**2
            transmissions.append(p_transfer)
            
        total_efficiency = np.prod(transmissions)
        loss_db = -10 * np.log10(total_efficiency)
        results[wl] = (total_efficiency, loss_db)
        
        print(f"✅ Total Transmission: {total_efficiency*100:.2f}%")
        print(f"✅ Insertion Loss: {loss_db:.4f} dB")

    return results

def plot_results(results):
    wls = list(results.keys())
    losses = [res[1] for res in results.values()]
    
    plt.figure(figsize=(8, 5))
    plt.bar([str(w) for w in wls], losses, color=['navy', 'darkred'], alpha=0.7)
    plt.ylabel("Insertion Loss (dB)")
    plt.xlabel("Wavelength (µm)")
    plt.title("Phase 2.2: Safari Coupler Performance (O vs C Band)")
    plt.grid(axis='y', linestyle='--', alpha=0.6)
    
    # Add target line
    plt.axhline(y=1.0, color='green', linestyle=':', label='Target (<1dB)')
    plt.legend()
    plt.show()

if __name__ == "__main__":
    sim_results = run_safari_eme_sim()
    plot_results(sim_results)