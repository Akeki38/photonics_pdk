import gdsfactory as gdf
from pypdk.layers import LAYER


def xs_strip(width=0.5, layer=LAYER.WG):
    return gdf.cross_section.cross_section(
        width=width,
        layer=layer,
        bbox_layers=[LAYER.OXIDE],
        bbox_offsets=[2.0],
    )


def xs_rib(width=0.5, slab_width=2.0):
    slab = gdf.cross_section.Section(
        width=slab_width,
        layer=LAYER.SLAB,
        name="slab"
    )
    return gdf.cross_section.cross_section(
        width=width,
        layer=LAYER.WG,
        sections=[slab]
    )


strip = xs_strip()
rib = xs_rib()