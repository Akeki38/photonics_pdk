# Layer stack definition for the SiN process design kit

# Specifications for the SiN and BOX layers
SiN_LAYER_THICKNESS = 0.4  # Thickness of the SiN layer in micrometers
BOX_LAYER_THICKNESS = 3.0   # Thickness of the BOX layer in micrometers

# Refractive indices
SiN_REFR_INDEX = 2.05       # Refractive index of SiN
BOX_REFR_INDEX = 1.445      # Refractive index of BOX (SiO2)

def get_layer_stack():
    """Returns the layer stack for the SiN PDK."""
    return {
        "SiN": {
            "thickness": SiN_LAYER_THICKNESS,
            "refractive_index": SiN_REFR_INDEX
        },
        "BOX": {
            "thickness": BOX_LAYER_THICKNESS,
            "refractive_index": BOX_REFR_INDEX
        }
    }