# 📋 Photonics PDK Project

## Overview
The Photonics PDK Project is designed to facilitate the development and characterization of photonic devices using a Silicon Nitride (SiN) process design kit (PDK). This project includes a comprehensive set of notebooks, modules, and documentation to support various analyses and simulations related to photonic circuits.

## Notebooks
- **01_wg_modes_ocband_enhanced.ipynb**: Enhanced waveguide mode characterization for the SiN PDK, including detailed metrics, visualizations, and analysis of effective and group indices for both O-band and C-band.
- **02_edge_coupler_fdt.ipynb**: Focuses on the finite-difference time-domain (FDTD) simulation of the edge coupler, analyzing coupling losses and performance metrics for the SiN platform.
- **...other_notebooks.ipynb**: Placeholder for additional notebooks that may contain various analyses, simulations, or documentation related to the photonics PDK project.

## Package Structure
- **pypdk**: Contains modules that define the SiN layer stack, cross-section definitions, and edge coupler designs.
  - **layers_sin_oc.py**: Defines the layer stack for the SiN PDK.
  - **xs_sin_oc.py**: Contains cross-section definitions for various waveguide types.
  - **components/edge_coupler.py**: Implements the edge coupler design and simulation functions.
  
- **src**: Placeholder for additional Python modules that may contain utility functions or classes to support the project.

## Installation
To set up the project, ensure you have the required dependencies listed in `requirements.txt`. You can install them using pip:

```bash
pip install -r requirements.txt
```

## Usage
After installing the dependencies, you can run the Jupyter notebooks to explore the waveguide modes and edge coupler simulations. Each notebook contains detailed instructions and examples for usage.

## Contribution
Contributions to the project are welcome. Please feel free to submit issues or pull requests for enhancements or bug fixes.

## License
This project is licensed under the MIT License. See the LICENSE file for more details.