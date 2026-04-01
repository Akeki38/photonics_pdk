import gdsfactory as gf
from pypdk.layers_sin_oc import LAYER

def ensure_tuple(l):
    """Ensures a layer is a tuple, even if defined as a list [1, 0]."""
    return tuple(l) if isinstance(l, list) else l

def xs_sin_strip(
    width: float = 1.0,
    layer=LAYER.SIN_CORE,
    cladding_offset: float = 2.0,
):
    """Fully etched SiN strip waveguide cross-section."""
    return gf.cross_section.cross_section(
        width=width,
        layer=ensure_tuple(layer),
        bbox_layers=(ensure_tuple(LAYER.CLADDING_SIO2),),
        bbox_offsets=(cladding_offset,),
    )

def xs_sin_rib(
    width: float = 1.0,
    slab_width: float = 2.5,
):
    """SiN rib waveguide cross-section."""
    slab = gf.cross_section.Section(
        width=slab_width,
        layer=ensure_tuple(LAYER.SLAB),
        name="slab",
    )
    return gf.cross_section.cross_section(
        width=width,
        layer=ensure_tuple(LAYER.SIN_CORE),
        sections=(slab,),
    )

def xs_sin_heater(
    width: float = 1.0,
    heater_width: float = 2.0,
    heater_offset: float = 1.5,
):
    """Strip waveguide with heater."""
    heater_section = gf.cross_section.Section(
        width=heater_width,
        offset=heater_offset,
        layer=ensure_tuple(LAYER.HEATER),
        name="heater",
    )
    return gf.cross_section.cross_section(
        width=width,
        layer=ensure_tuple(LAYER.SIN_CORE),
        sections=(heater_section,),
    )

# Refined xs_sin_oc.py snippets
def xs_edge_coupler_core(width: float = 0.17):
    """Narrow SiN tip for edge coupler."""
    return gf.cross_section.cross_section(
        width=width,
        layer=ensure_tuple(LAYER.SIN_CORE),
        # Ensure the interior of the tuple is also forced to tuple
        bbox_layers=(ensure_tuple(LAYER.CLADDING_SION),), 
        bbox_offsets=(2.0,),
    )

def xs_edge_coupler_wg(
    width: float = 1.0,
):
    """Regular SiN waveguide cross-section."""
    return xs_sin_strip(width=width)

# Convenience instances
sin_strip = xs_sin_strip()
sin_rib = xs_sin_rib()
sin_heater = xs_sin_heater()
edge_coupler_core = xs_edge_coupler_core()
edge_coupler_wg = xs_edge_coupler_wg()