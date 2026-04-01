# This file contains cross-section definitions for various waveguide types, including strip and rib geometries.

import gdsfactory as gf

def xs_sin_strip(width: float, thickness: float) -> gf.Component:
    """Create a strip waveguide cross-section."""
    c = gf.Component()
    c.add_polygon(gf.components.rectangle(size=(width, thickness), layer=gf.LAYER.WG))
    return c

def xs_sin_rib(width: float, thickness: float, rib_height: float) -> gf.Component:
    """Create a rib waveguide cross-section."""
    c = gf.Component()
    c.add_polygon(gf.components.rectangle(size=(width, thickness), layer=gf.LAYER.WG))
    c.add_polygon(gf.components.rectangle(size=(width, rib_height), layer=gf.LAYER.RIB))
    return c

# Additional cross-section definitions can be added here as needed.