# Helmholtz Coil Optimization Suite

A comprehensive Python application for designing and optimizing Helmholtz coil 
systems for magnetic field generation. This suite provides both first-order and 
geometric optimization capabilities with an intuitive graphical user interface.

## Overview

The Helmholtz Coil Optimization Suite is designed to help engineers and researchers 
ptimize Helmholtz coil configurations for maximum magnetic field strength while 
respecting practical constraints such as weight limits, power consumption, and 
geometric constraints.

### Key Features

- **First Order Optimization**: Quick optimization using analytical models
- **Geometric Optimization**: Detailed optimization considering coil geometry and wire specifications
- **Interactive GUI**: User-friendly interface for parameter input and results visualization
- **Wire Database**: Comprehensive AWG wire specifications for accurate calculations
- **Field Visualization**: 3D visualization of magnetic fields and coil geometries

## Project Structure

```
HelmPRO/
├── src/                          # Source code
│   ├── helm_opt_GUI.py          # Main GUI application
│   ├── run_helm_opt_GUI.py      # GUI launcher script
│   ├── FirstOrderOptimizer.py   # First-order optimization algorithms
│   ├── GeometryOptimizer.py     # Geometric optimization algorithms
│   ├── electromagnet.py         # Electromagnet simulation classes
│   ├── helmholtz_utils.py       # Utility functions
│   └── MWS_wire_data.csv        # Wire specifications database
├── docs/                         # Documentation
│   ├── README.md                # This file
│   ├── INSTALLATION.md          # Installation guide
│   ├── USER_GUIDE.md            # User manual
│   ├── API_REFERENCE.md         # API documentation
│   └── EXAMPLES.md              # Examples and tutorials
└── README.md                    # Project root README
```

## Quick Start

1. **Installation**: See [INSTALLATION.md](INSTALLATION.md) for detailed setup instructions
2. **Running the Application**: 
   ```bash
   python src/run_helm_opt_GUI.py
   ```
3. **Basic Usage**: See [USER_GUIDE.md](USER_GUIDE.md) for step-by-step instructions

## Documentation

- **[Installation Guide](INSTALLATION.md)**: Complete setup instructions
- **[User Guide](USER_GUIDE.md)**: Detailed usage instructions
- **[API Reference](API_REFERENCE.md)**: Technical documentation for developers
- **[Examples](EXAMPLES.md)**: Tutorials and example projects

## Features in Detail

### First Order Optimization
- Rapid optimization using analytical models
- Considers weight, power, and geometric constraints
- Provides initial design estimates

### Geometric Optimization
- Detailed finite element analysis
- Considers actual wire specifications and coil geometry
- More accurate field calculations

### Interactive GUI
- Intuitive parameter input
- Real-time optimization progress
- Results visualization and export

## Requirements

- Python 3.7+
- Required packages: tkinter, matplotlib, numpy, pandas, scipy
- See [INSTALLATION.md](INSTALLATION.md) for complete requirements

## Contributing

This project is part of academic research. For questions or contributions, please contact the development team.

## License

This project is developed for academic research purposes. Please refer to the project documentation for usage terms.

## Contact

**Author**: Aren Mowreader  
**Institution**: Oregon State University  
**Lab**: Strongly Coupled Systems Lab  
**Date**: 2024-2025

---

For detailed information, please refer to the individual documentation files in this directory.
