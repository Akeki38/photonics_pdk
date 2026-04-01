import gdsfactory as gf
from pypdk.layers import LAYER
from pypdk.xs import strip


@gf.cell
def mmi2x2_custom(
    width_mmi: float = 3.0,
    length_mmi: float = 15.0,
    width_taper: float = 1.0,
    length_taper: float = 5.0,
    port_offset: float = 0.6,
    output_offset_ratio: float = 1.0,
) -> gf.Component:

    c = gf.Component()

    # 1. MMI body
    mmi_body = c << gf.components.rectangle(
        size=(length_mmi, width_mmi),
        layer=LAYER.WG,
        centered=True,
    )

    # 2. Define the wide cross-section for the taper output
    xs_wide = gf.cross_section.cross_section(
        width=width_taper,
        layer=LAYER.WG,
    )

    # 3. KFactory-compatible taper between two cross-sections
    taper = gf.components.taper_cross_section(
        length=length_taper,
        cross_section1=strip,     # 0.5 µm
        cross_section2=xs_wide,   # 1.0 µm
    )

    # 4. Port positions
    y_in = port_offset
    y_out = port_offset * output_offset_ratio

    p1_pos = (-length_mmi / 2, y_in)
    p2_pos = (-length_mmi / 2, -y_in)
    p3_pos = (length_mmi / 2, y_out)
    p4_pos = (length_mmi / 2, -y_out)

    # 5. Add taper references and connect
    t1 = c << taper
    t1.connect(
        "o2",
        other=gf.Port(
            name="temp1",
            center=p1_pos,
            orientation=180,
            width=width_taper,
            layer=LAYER.WG,
        ),
    )

    t2 = c << taper
    t2.connect(
        "o2",
        other=gf.Port(
            name="temp2",
            center=p2_pos,
            orientation=180,
            width=width_taper,
            layer=LAYER.WG,
        ),
    )

    t3 = c << taper
    t3.connect(
        "o2",
        other=gf.Port(
            name="temp3",
            center=p3_pos,
            orientation=0,
            width=width_taper,
            layer=LAYER.WG,
        ),
    )

    t4 = c << taper
    t4.connect(
        "o2",
        other=gf.Port(
            name="temp4",
            center=p4_pos,
            orientation=0,
            width=width_taper,
            layer=LAYER.WG,
        ),
    )

    # 6. Expose ports (thin ends of the tapers)
    c.add_port("o1", port=t1.ports["o1"])
    c.add_port("o2", port=t2.ports["o1"])
    c.add_port("o3", port=t3.ports["o1"])
    c.add_port("o4", port=t4.ports["o1"])

    #c.flatten()
    return c


if __name__ == "__main__":
    mmi = mmi2x2_custom(port_offset=1, output_offset_ratio=1)
    mmi.show()