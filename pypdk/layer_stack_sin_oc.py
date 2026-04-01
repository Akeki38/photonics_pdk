from gdsfactory.technology import LayerStack, LayerLevel
from pypdk.layers_sin_oc import LAYER

def get_safari_layer_stack() -> LayerStack:
    return LayerStack(
        layers=dict(
            core=LayerLevel(
                layer=LAYER.SIN_CORE,
                thickness=0.4,
                zmin=0.0,
                material="SiN",
                info={"n": 1.9963}, # Exact O-band value
            ),
            sion=LayerLevel(
                layer=LAYER.CLADDING_SION,
                thickness=7.4,
                zmin=0.4,
                material="SiON",
                info={"n": 1.505},  # The "Safari" value
            ),
            sio2_top=LayerLevel(
                layer=LAYER.CLADDING_SIO2,
                thickness=1.0,
                zmin=7.8,
                material="SiO2",
                info={"n": 1.4468},
            ),
        )
    )
LAYER_STACK = get_safari_layer_stack()