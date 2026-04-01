# edge_coupler.py

"""
Edge Coupler Design Module for SiN PDK

This module implements the edge coupler design, including functions for creating and simulating the coupler geometry.
"""

import gdsfactory as gf
import numpy as np

def create_edge_coupler(width, height, length, num_segments=5):
    """
    Create an edge coupler geometry.

    Parameters:
    - width: Width of the coupler (µm)
    - height: Height of the coupler (µm)
    - length: Length of the coupler (µm)
    - num_segments: Number of segments in the taper

    Returns:
    - edge_coupler: GDSFactory component representing the edge coupler
    """
    # Create a taper shape
    taper = gf.components.taper(
        width1=width,
        width2=0,
        length=length,
        num_segments=num_segments,
    )

    # Create a rectangle for the coupler body
    coupler_body = gf.components.rectangle(
        size=(width, height),
        layer=gf.LAYER.WG,
    )

    # Combine taper and body
    edge_coupler = gf.Component("edge_coupler")
    edge_coupler.add_ref(taper)
    edge_coupler.add_ref(coupler_body)

    return edge_coupler

def simulate_coupling_loss(edge_coupler, wavelength):
    """
    Simulate the coupling loss of the edge coupler.

    Parameters:
    - edge_coupler: The edge coupler component
    - wavelength: Wavelength of operation (µm)

    Returns:
    - loss: Estimated coupling loss (dB)
    """
    # Placeholder for simulation logic
    # This should interface with a simulation tool to calculate loss
    loss = np.random.uniform(0.5, 2.0)  # Simulated loss value
    return loss

# Example usage
if __name__ == "__main__":
    coupler = create_edge_coupler(width=1.0, height=0.4, length=5.0)
    loss = simulate_coupling_loss(coupler, wavelength=1.55)
    print(f"Coupling Loss: {loss:.2f} dB")