import gdsfactory as gf
from pypdk.layer_sin_oc import LAYER


def xs_sin_strip(
    width: float = 1.0,
    layer=LAYER.SIN_CORE,
    cladding_offset: float = 2.0,
):
    """Fully etched SiN strip waveguide cross-section.

    - Core: 400 nm SiN (layer SIN_CORE)
    - Below: 3 µm BOX (implicit, for simulation stack definition)
    - Above: SiON + SiO2 cladding (represented via bbox layers)
    """
    return gf.cross_section.cross_section(
        width=width,
        layer=layer,
        bbox_layers=[LAYER.CLADDING_SIO2],
        bbox_offsets=[cladding_offset],
    )


def xs_sin_rib(
    width: float = 1.0,
    slab_width: float = 2.5,
):
    """SiN rib waveguide cross-section.

    - Core: SIN_CORE
    - Slab: SLAB (for optional shallow-etch structures)
    """
    slab = gf.cross_section.Section(
        width=slab_width,
        layer=LAYER.SLAB,
        name="slab",
    )
    return gf.cross_section.cross_section(
        width=width,
        layer=LAYER.SIN_CORE,
        sections=[slab],
    )


def xs_sin_heater(
    width: float = 1.0,
    heater_width: float = 2.0,
    heater_offset: float = 1.5,
):
    """Strip waveguide with a heater above (for rings, MZIs).

    - Waveguide: SIN_CORE
    - Heater: HEATER on top cladding, shifted by heater_offset.
    """
    heater_section = gf.cross_section.Section(
        width=heater_width,
        offset=heater_offset,
        layer=LAYER.HEATER,
        name="heater",
    )
    return gf.cross_section.cross_section(
        width=width,
        layer=LAYER.SIN_CORE,
        sections=[heater_section],
    )


def xs_edge_coupler_core(
    width: float = 0.17,
):
    """Narrow SiN tip at the chip facet for edge coupler.

    This matches the narrow tip region (~0.17 µm) of the multi-segment inverse taper. [file:11]
    """
    return gf.cross_section.cross_section(
        width=width,
        layer=LAYER.SIN_CORE,
        bbox_layers=[LAYER.CLADDING_SION],
        bbox_offsets=[2.0],
    )


def xs_edge_coupler_wg(
    width: float = 1.0,
):
    """Regular SiN waveguide cross-section used at the end of the edge coupler.

    Same core as xs_sin_strip, but kept separate for clarity in edge-coupler code.
    """
    return xs_sin_strip(width=width)


# Convenience instances
sin_strip = xs_sin_strip()
sin_rib = xs_sin_rib()
sin_heater = xs_sin_heater()
edge_coupler_core = xs_edge_coupler_core()
edge_coupler_wg = xs_edge_coupler_wg()
