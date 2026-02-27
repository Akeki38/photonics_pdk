from gdsfactory.typings import Layer
from pydantic import BaseModel


class LayerMap(BaseModel):
    """Layer map for a SiN O/C-band platform (inspired by Safari et al.)."""

    # Core photonics
    SIN_CORE: Layer = (1, 0)        # 400 nm SiN waveguide core
    SLAB: Layer = (2, 0)            # Optional SiN slab / shallow etch
    BOX: Layer = (3, 0)             # 3 µm SiO2 BOX (for reference / drawings)
    CLADDING_SION: Layer = (4, 0)   # 7.4 µm SiON upper cladding region
    CLADDING_SIO2: Layer = (5, 0)   # 1 µm SiO2 top cladding over SiON

    # Edge coupler / special
    FACET_OPEN: Layer = (10, 0)     # Facet etch / opening for edge coupling

    # Metals / heaters
    HEATER: Layer = (20, 0)         # NiCr or generic heater
    METAL1: Layer = (21, 0)         # Contact metal (e.g. Au)
    METAL_OPEN: Layer = (22, 0)     # Via / pad opening

    # Annotations / utility
    TEXT: Layer = (66, 0)
    PORT: Layer = (1, 10)           # Pin layer for connectivity checks
    DEVREC: Layer = (68, 0)         # Device recognition layer
    FLOORPLAN: Layer = (99, 0)      # Chip outline / floorplan

    class Config:
        frozen = True  # Protects layers from accidental changes


LAYER = LayerMap()
