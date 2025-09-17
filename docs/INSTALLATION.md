# Installation Guide

This guide will help you install and set up the Helmholtz Coil Optimization Suite on your system.

## System Requirements

### Operating System
- Windows 10/11
- macOS 10.14+
- Linux (Ubuntu 18.04+, CentOS 7+)

### Hardware Requirements
- **RAM**: Minimum 4GB, Recommended 8GB+
- **Storage**: 500MB free space
- **CPU**: Any modern processor (optimization calculations can be CPU-intensive)

## Python Requirements

### Python Version
- **Required**: Python 3.7 or higher
- **Recommended**: Python 3.9 or higher

### Check Your Python Version
```bash
python --version
# or
python3 --version
```

If you don't have Python installed, download it from [python.org](https://www.python.org/downloads/).

## Installation Methods

### Method 1: Direct Installation (Recommended)

1. **Clone or Download the Project**
   ```bash
   git clone <repository-url>
   # or download and extract the ZIP file
   ```

2. **Navigate to Project Directory**
   ```bash
   cd HelmPRO
   ```

3. **Install Required Packages**
   ```bash
   pip install -r requirements.txt
   ```
   
   If `requirements.txt` doesn't exist, install packages manually:
   ```bash
   pip install numpy matplotlib pandas scipy tkinter
   ```

4. **Verify Installation**
   ```bash
   python src/run_helm_opt_GUI.py
   ```

### Method 2: Using Virtual Environment (Recommended for Development)

1. **Create Virtual Environment**
   ```bash
   python -m venv helmholtz_env
   ```

2. **Activate Virtual Environment**
   
   **Windows:**
   ```bash
   helmholtz_env\Scripts\activate
   ```
   
   **macOS/Linux:**
   ```bash
   source helmholtz_env/bin/activate
   ```

3. **Install Dependencies**
   ```bash
   pip install numpy matplotlib pandas scipy
   ```

4. **Run the Application**
   ```bash
   python src/run_helm_opt_GUI.py
   ```

### Method 3: Using Conda

1. **Create Conda Environment**
   ```bash
   conda create -n helmholtz python=3.9
   conda activate helmholtz
   ```

2. **Install Packages**
   ```bash
   conda install numpy matplotlib pandas scipy
   pip install tkinter  # tkinter may need to be installed separately
   ```

3. **Run the Application**
   ```bash
   python src/run_helm_opt_GUI.py
   ```

## Required Python Packages

### Core Dependencies
- **numpy** (>=1.19.0): Numerical computations
- **matplotlib** (>=3.3.0): Plotting and visualization
- **pandas** (>=1.3.0): Data manipulation and CSV handling
- **scipy** (>=1.7.0): Scientific computing and optimization

### GUI Dependencies
- **tkinter**: GUI framework (usually included with Python)

### Optional Dependencies
- **jupyter**: For running example notebooks
- **ipython**: Enhanced Python shell

## Installation Verification

### Test Basic Functionality
```python
# Test script to verify installation
import sys
import os
sys.path.append('src')

try:
    from electromagnet import Wire, PowerSupply, Emag
    from FirstOrderOptimizer import optimize_helmholtz
    from GeometryOptimizer import optimize_electromagnet_geometry
    print("✓ All modules imported successfully")
    
    # Test basic functionality
    wire = Wire(14)
    ps = PowerSupply("Test", 100, 10, 1000)
    print("✓ Basic classes instantiated successfully")
    
except ImportError as e:
    print(f"✗ Import error: {e}")
except Exception as e:
    print(f"✗ Error: {e}")
```

### Test GUI Launch
```bash
python src/run_helm_opt_GUI.py
```

The GUI should open without errors. If you see any error messages, check the troubleshooting section below.

## Troubleshooting

### Common Issues

#### 1. "No such file or directory: MWS_wire_data.csv"
**Solution**: Make sure you're running the application from the correct directory:
```bash
# Run from the HelmPRO directory, not from src/
cd HelmPRO
python src/run_helm_opt_GUI.py
```

#### 2. "ModuleNotFoundError: No module named 'tkinter'"
**Solution**: Install tkinter (varies by system):
- **Ubuntu/Debian**: `sudo apt-get install python3-tk`
- **CentOS/RHEL**: `sudo yum install tkinter`
- **Windows**: Usually included with Python
- **macOS**: Usually included with Python

#### 3. "ImportError: No module named 'numpy'"
**Solution**: Install required packages:
```bash
pip install numpy matplotlib pandas scipy
```

#### 4. GUI Doesn't Open
**Possible causes**:
- Missing tkinter installation
- Display issues (Linux)
- Python path issues

**Solutions**:
- Verify tkinter: `python -c "import tkinter"`
- For Linux display issues: `export DISPLAY=:0`
- Check Python path and virtual environment activation

#### 5. Performance Issues
**For slow optimization**:
- Reduce optimization parameters
- Use first-order optimization for initial estimates
- Close other applications to free up memory

### Getting Help

If you encounter issues not covered here:

1. Check the [User Guide](USER_GUIDE.md) for usage questions
2. Review the [API Reference](API_REFERENCE.md) for technical details
3. Check the project documentation for known issues
4. Contact the development team

## Development Setup

### For Contributors

1. **Fork the Repository**
2. **Clone Your Fork**
   ```bash
   git clone <your-fork-url>
   cd HelmPRO
   ```

3. **Create Development Environment**
   ```bash
   python -m venv dev_env
   source dev_env/bin/activate  # or dev_env\Scripts\activate on Windows
   pip install -r requirements.txt
   ```

4. **Install Development Dependencies**
   ```bash
   pip install pytest black flake8  # for testing and code formatting
   ```

5. **Run Tests** (if available)
   ```bash
   python -m pytest tests/
   ```

## Uninstallation

To remove the application:

1. **Deactivate Virtual Environment** (if used)
   ```bash
   deactivate
   ```

2. **Remove Virtual Environment** (if created)
   ```bash
   rm -rf helmholtz_env  # or delete the folder manually
   ```

3. **Remove Project Directory**
   ```bash
   rm -rf HelmPRO  # or delete the folder manually
   ```

4. **Uninstall Packages** (optional)
   ```bash
   pip uninstall numpy matplotlib pandas scipy
   ```

---

**Next Steps**: After installation, proceed to the [User Guide](USER_GUIDE.md) to learn how to use the application.
