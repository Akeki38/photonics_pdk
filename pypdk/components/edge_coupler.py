from __future__ import annotations

__all__ = [
    "sin_edge_coupler_oc",
]

import gdsfactory as gf
from gdsfactory.component import Component
from gdsfactory.typings import ComponentSpec, CrossSectionSpec, Float2
from pypdk.layers_sin_oc import LAYER
from pypdk.xs_sin_oc import xs_edge_coupler_core, xs_edge_coupler_wg


@gf.cell
def sin_edge_coupler_oc(
    # SiN inverse taper parameters (Table 1 in Safari et al. [file:11])
    w_facet: float = 0.17,        # Wtip at chip facet (µm) [file:11]
    w_out: float = 1.0,           # Final SiN waveguide width (µm) [file:11]

    # Multi-segment SiN taper: widths and lengths (Table 1) [file:11]
    w_taper1: float = 0.3,
    l_taper1: float = 400.0,
    w_taper2: float = 0.45,
    l_taper2: float = 350.0,
    w_taper3: float = 0.7,
    l_taper3: float = 20.0,
    l_taper4: float = 10.0,       # final linear segment to w_out [file:11]

    # SiON cladding taper region dimensions (top view) [file:11]
    w_sion_facet: float = 14.0,   # W1 at facet (µm)
    w_sion_mid: float = 1.9,      # W2 mid width (µm)
    sion_length: float = 770.0,   # total SiON taper length (µm) [file:11]

    # Extra lengths
    l_tip: float = 5.0,           # short constant tip at facet
    l_straight_after: float = 20.0,  # straight SiN waveguide after taper

    # Cross-sections
    xs_tip: CrossSectionSpec = xs_edge_coupler_core,
    xs_wg: CrossSectionSpec = xs_edge_coupler_wg,
) -> Component:
    """O- and C-band dual-polarization edge coupler on SiN (Safari-style) [file:11]."""

    c = Component()

    # -------------------------
    # 1. SiN inverse taper (multi-segment)
    # -------------------------
    x = 0.0

    # 1a) Narrow tip (constant width)
    tip = gf.components.straight(
        length=l_tip,
        cross_section=xs_tip(width=w_facet),
    )
    ref_tip = c << tip
    ref_tip.dmove((x, 0))
    prev = ref_tip
    x += l_tip

    # 1b) Multi-segment tapers (Table 1 parameters) [file:11]
    taper_specs = (
        (w_facet, w_taper1, l_taper1),
        (w_taper1, w_taper2, l_taper2),
        (w_taper2, w_taper3, l_taper3),
        (w_taper3, w_out, l_taper4),
    )

    for i, (w1, w2, length) in enumerate(taper_specs):
        taper = gf.components.taper(
            length=length,
            width1=w1,
            width2=w2,
            cross_section=xs_tip,
        )
        ref_taper = c << taper
        ref_taper.connect("o1", prev.ports["o2"])
        prev = ref_taper
        x += length

    # 1c) Straight waveguide after taper
    wg_after = gf.components.straight(
        length=l_straight_after,
        cross_section=xs_wg(width=w_out),
    )
    ref_wg = c << wg_after
    ref_wg.connect("o1", prev.ports["o2"])

    # -------------------------
    # 2. SiON taper cladding [file:11]
    # -------------------------
    half_w_facet = w_sion_facet / 2.0
    half_w_mid = w_sion_mid / 2.0

    pts_sion = (
        (0.0, -half_w_facet),
        (0.0, half_w_facet),
        (sion_length, half_w_mid),
        (sion_length, -half_w_mid),
    )
    c.add_polygon(pts_sion, layer=LAYER.CLADDING_SION)

    # -------------------------
    # 3. SiO2 top cladding (protective layer) [file:11]
    # -------------------------
    x_min, x_max = -10.0, sion_length + 30.0
    y_max = max(half_w_facet, half_w_mid) + 2.0
    pts_sio2 = (
        (x_min, -y_max),
        (x_min, y_max),
        (x_max, y_max),
        (x_max, -y_max),
    )
    c.add_polygon(pts_sio2, layer=LAYER.CLADDING_SIO2)

    # -------------------------
    # 4. Facet opening marker [file:11]
    # -------------------------
    facet_open_width = w_sion_facet + 4.0
    half_facet = facet_open_width / 2.0
    pts_facet = (
        (-5.0, -half_facet),
        (-5.0, half_facet),
        (0.0, half_facet),
        (0.0, -half_facet),
    )
    c.add_polygon(pts_facet, layer=LAYER.FACET_OPEN)

# -------------------------
    # 5. Ports (FIXED)
    # -------------------------
    c.add_port(
        name="o1",
        port=ref_wg.ports["o2"],
        port_type="optical",
    )
    
    # We move the port to the same layer as the SiN core 
    # and ensure the width covers the mode (not just the tiny tip)
    c.add_port(
        name="o2",
        center=ref_tip.ports["o1"].center,
        width=w_sion_facet, # This is good, it covers the cladding mode
        orientation=180,
        port_type="optical", # Changed from "edge_coupler" for consistency
        layer=LAYER.SIN_CORE,     # CRITICAL: Must be a layer in your LayerStack
    )

    # c.auto_rename_ports() # OPTIONAL: Comment this out to keep 'o1' and 'o2'
    return c


if __name__ == "__main__":
    c = sin_edge_coupler_oc()
    c.pprint_ports()
    c.show()