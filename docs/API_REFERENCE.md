# API Reference

This document provides detailed technical documentation for the Helmholtz Coil Optimization Suite modules and classes.

## Table of Contents

1. [Module Overview](#module-overview)
2. [electromagnet.py](#electromagnetpy)
3. [FirstOrderOptimizer.py](#firstorderoptimizerpy)
4. [GeometryOptimizer.py](#geometryoptimizerpy)
5. [helmholtz_utils.py](#helmholtz_utilspy)
6. [helm_opt_GUI.py](#helm_opt_guipy)

## Module Overview

The codebase is organized into several modules:

- **electromagnet.py**: Core electromagnet simulation classes
- **FirstOrderOptimizer.py**: First-order optimization algorithms
- **GeometryOptimizer.py**: Geometric optimization algorithms
- **helmholtz_utils.py**: Utility functions and helpers
- **helm_opt_GUI.py**: Graphical user interface

## electromagnet.py

### PowerSupply Class

Represents a power supply with voltage, current, and power specifications.

#### Constructor
```python
PowerSupply(name, max_voltage, max_current, max_power)
```

**Parameters:**
- `name` (str): Power supply name/model
- `max_voltage` (float): Maximum voltage output (V)
- `max_current` (float): Maximum current output (A)
- `max_power` (float): Maximum power output (W)

**Attributes:**
- `constant_current_resistance` (float): Resistance threshold for constant current mode
- `constant_voltage_resistance` (float): Resistance threshold for constant voltage mode

**Example:**
```python
ps = PowerSupply("PS-1000", 100, 10, 1000)
```

### Wire Class

Represents wire specifications loaded from AWG data.

#### Constructor
```python
Wire(AWG)
```

**Parameters:**
- `AWG` (int): American Wire Gauge size (6-56)

**Attributes:**
- `AWG` (int): Wire gauge size
- `diameter_min_m` (float): Minimum diameter (m)
- `diameter_nom_m` (float): Nominal diameter (m)
- `diameter_max_m` (float): Maximum diameter (m)
- `resistance_min_ohm_per_ft` (float): Minimum resistance per foot
- `resistance_nom_ohm_per_ft` (float): Nominal resistance per foot
- `resistance_max_ohm_per_ft` (float): Maximum resistance per foot
- `feet_per_pound` (float): Length per pound (ft)
- `pounds_per_1000ft` (float): Weight per 1000 feet (lbs)
- `circular_mils` (float): Cross-sectional area (circular mils)
- `ohms_per_meter` (float): Resistance per meter
- `lbs_per_meter` (float): Weight per meter (lbs)

**Example:**
```python
wire = Wire(14)  # 14 AWG wire
print(f"Diameter: {wire.diameter_nom_m*1000:.2f} mm")
```

### Emag Class

Main electromagnet class for field simulation and geometry management.

#### Constructor
```python
Emag(power_supply, wire)
```

**Parameters:**
- `power_supply` (PowerSupply): Power supply object
- `wire` (Wire): Wire object

**Key Methods:**

##### Geometry Management
```python
add_turn(center, radius, geometry_index=1, points_per_turn=1000)
```
Add a single turn to the coil geometry.

**Parameters:**
- `center` (ndarray): Center coordinates [x, y, z]
- `radius` (float): Turn radius (m)
- `geometry_index` (int): 1 for geometry_1, 2 for geometry_2
- `points_per_turn` (int): Number of points per turn

```python
add_mirrored_turns(radius, separation, center=np.array([0, 0, 0]), points_per_turn=1000)
```
Add two mirrored turns for Helmholtz configuration.

**Parameters:**
- `radius` (float): Turn radius (m)
- `separation` (float): Distance between turns (m)
- `center` (ndarray): Center point between turns
- `points_per_turn` (int): Number of points per turn

##### Field Analysis
```python
def_field(x_range, y_range, z_range, points_per_axis=20)
```
Define the field analysis region.

**Parameters:**
- `x_range` (tuple): (x_min, x_max) range
- `y_range` (tuple): (y_min, y_max) range
- `z_range` (tuple): (z_min, z_max) range
- `points_per_axis` (int): Points per axis

```python
calc_b_field()
```
Calculate magnetic field using Biot-Savart law.

```python
calc_b_field_trapz()
```
Calculate magnetic field using trapezoidal integration.

**Returns:** ndarray of shape (n_points, 3) with Bx, By, Bz components

##### Parameter Calculation
```python
update_parameters()
```
Update all calculated parameters (length, weight, resistance, power, current, voltage).

**Individual calculation methods:**
- `calc_length()`: Calculate total wire length
- `calc_weight()`: Calculate wire weight
- `calc_resistance()`: Calculate wire resistance
- `calc_power()`: Calculate power consumption
- `calc_current()`: Calculate operating current
- `calc_voltage()`: Calculate operating voltage

**Example:**
```python
# Create electromagnet
ps = PowerSupply("Test", 100, 10, 1000)
wire = Wire(14)
emag = Emag(ps, wire)

# Add turns
emag.add_mirrored_turns(radius=0.1, separation=0.1)

# Define field and calculate
emag.def_field((-0.2, 0.2), (-0.2, 0.2), (-0.2, 0.2))
emag.calc_b_field()

# Get results
print(f"Field at center: {emag.b_field[0]}")
print(f"Power: {emag.power} W")
```

## FirstOrderOptimizer.py

### optimize_helmholtz Function

Main function for first-order optimization.

```python
optimize_helmholtz(radius_m, weight_limit_lbs, max_power_w, 
                  fixed_current=None, fixed_voltage=None, fixed_awg=None)
```

**Parameters:**
- `radius_m` (float): Coil radius (m)
- `weight_limit_lbs` (float): Weight limit per coil (lbs)
- `max_power_w` (float): Maximum power budget (W)
- `fixed_current` (float, optional): Fixed current constraint (A)
- `fixed_voltage` (float, optional): Fixed voltage constraint (V)
- `fixed_awg` (float, optional): Fixed wire gauge constraint

**Returns:**
Dictionary with optimization results:
```python
{
    'success': bool,
    'optimal_awg': float,
    'operating_point': {
        'turns_per_coil': int,
        'current_A': float,
        'voltage_V': float,
        'power_W': float,
        'weight_single_coil_lbs': float,
        'weight_both_coils_lbs': float,
        'wire_length_m': float
    },
    'max_b_field_tesla': float,
    'message': str  # Error message if success=False
}
```

**Example:**
```python
result = optimize_helmholtz(
    radius_m=0.125,
    weight_limit_lbs=75,
    max_power_w=10000
)

if result['success']:
    print(f"Optimal AWG: {result['optimal_awg']}")
    print(f"B-field: {result['max_b_field_tesla']} T")
else:
    print(f"Optimization failed: {result['message']}")
```

## GeometryOptimizer.py

### optimize_electromagnet_geometry Function

Main function for geometric optimization.

```python
optimize_electromagnet_geometry(power_supply_specs, wire_awg, base_radius, 
                               weight_limit, field_point, max_iterations=100, 
                               verbose=True)
```

**Parameters:**
- `power_supply_specs` (dict): Power supply specifications
  ```python
  {
      'max_power': float,    # W
      'max_current': float,  # A
      'max_voltage': float   # V
  }
  ```
- `wire_awg` (int): Wire gauge (6-56)
- `base_radius` (float): Base coil radius (m)
- `weight_limit` (float): Weight limit per coil (lbs)
- `field_point` (list): Field calculation point [x, y, z]
- `max_iterations` (int): Maximum optimization iterations
- `verbose` (bool): Print optimization progress

**Returns:**
Dictionary with optimization results:
```python
{
    'success': bool,
    'optimal_geometry': {
        'radial_layers': int,
        'axial_layers': int
    },
    'performance': {
        'b_field_magnitude': float,
        'weight': float,
        'power': float,
        'current': float,
        'voltage': float,
        'wire_length': float,
        'turns_total': int,
        'helm_turns': int
    },
    'optimization_info': {
        'global_iterations': int,
        'local_iterations': int,
        'total_evaluations': int
    },
    'message': str  # Error message if success=False
}
```

**Example:**
```python
ps_specs = {
    'max_power': 10000,
    'max_current': 100,
    'max_voltage': 100
}

result = optimize_electromagnet_geometry(
    power_supply_specs=ps_specs,
    wire_awg=14,
    base_radius=0.125,
    weight_limit=75,
    field_point=[0, 0, 0],
    max_iterations=100
)

if result['success']:
    geom = result['optimal_geometry']
    perf = result['performance']
    print(f"Radial layers: {geom['radial_layers']}")
    print(f"B-field: {perf['b_field_magnitude']} T")
```

### GeometryOptimizer Class

Advanced geometric optimization with more control options.

```python
GeometryOptimizer(power_supply_specs, wire_awg, base_radius, weight_limit)
```

**Methods:**
- `optimize(field_point, max_iterations=100)`: Run optimization
- `evaluate_geometry(radial_layers, axial_layers)`: Evaluate specific geometry
- `get_best_result()`: Get best optimization result

## helmholtz_utils.py

Utility functions for Helmholtz coil calculations.

### Key Functions

```python
helmholtz_field_strength(turns, current, radius, separation)
```
Calculate magnetic field strength for Helmholtz configuration.

**Parameters:**
- `turns` (int): Number of turns per coil
- `current` (float): Current (A)
- `radius` (float): Coil radius (m)
- `separation` (float): Distance between coils (m)

**Returns:** Magnetic field strength (T)

```python
optimal_helmholtz_separation(radius)
```
Calculate optimal separation for Helmholtz configuration.

**Parameters:**
- `radius` (float): Coil radius (m)

**Returns:** Optimal separation (m)

```python
wire_resistance_per_meter(awg)
```
Get wire resistance per meter for given AWG.

**Parameters:**
- `awg` (int): Wire gauge

**Returns:** Resistance per meter (Ω/m)

## helm_opt_GUI.py

### HelmholtzGUI Class

Main GUI application class.

#### Constructor
```python
HelmholtzGUI(root)
```

**Parameters:**
- `root` (tk.Tk): Tkinter root window

#### Key Methods

##### First Order Optimization
```python
run_first_order_optimization()
```
Run first-order optimization with current GUI parameters.

```python
clear_first_order_results()
```
Clear first-order optimization results.

```python
sync_first_order_to_geometric()
```
Sync first-order results to geometric optimization tab.

##### Geometric Optimization
```python
run_geometric_optimization()
```
Run geometric optimization with current GUI parameters.

```python
clear_geometric_results()
```
Clear geometric optimization results.

```python
sync_geometric_to_first_order()
```
Sync geometric results to first-order optimization tab.

##### Input Validation
```python
validate_first_order_inputs()
```
Validate first-order optimization inputs.

**Returns:** bool - True if valid, False otherwise

```python
validate_geometric_inputs()
```
Validate geometric optimization inputs.

**Returns:** bool - True if valid, False otherwise

### Main Function

```python
main()
```
Main function to run the GUI application.

**Usage:**
```python
if __name__ == "__main__":
    main()
```

## Data Files

### MWS_wire_data.csv

Wire specifications database with columns:
- `SIZE_AWG`: American Wire Gauge size
- `DIAMETER_MIN`: Minimum diameter (inches)
- `DIAMETER_NOM`: Nominal diameter (inches)
- `DIAMETER_MAX`: Maximum diameter (inches)
- `RESISTANCE_MIN`: Minimum resistance per foot (Ω)
- `RESISTANCE_NOM`: Nominal resistance per foot (Ω)
- `RESISTANCE_MAX`: Maximum resistance per foot (Ω)
- `FEET_PER_POUND`: Length per pound (ft)
- `POUNDS_PER_1000FT`: Weight per 1000 feet (lbs)
- `CIRCULAR_MILS`: Cross-sectional area (circular mils)
- `ohms_per_meter`: Resistance per meter (Ω/m)
- `lbs_per_meter`: Weight per meter (lbs)

## Error Handling

### Common Exceptions

#### FileNotFoundError
- **Cause**: Missing MWS_wire_data.csv file
- **Solution**: Ensure CSV file is in src/ directory

#### ValueError
- **Cause**: Invalid AWG size or parameter values
- **Solution**: Check parameter ranges and validity

#### ImportError
- **Cause**: Missing required dependencies
- **Solution**: Install required packages

### Error Messages

The optimization functions return error messages in the result dictionary:
```python
result = optimize_helmholtz(...)
if not result['success']:
    print(f"Error: {result['message']}")
```

## Performance Considerations

### Optimization Speed
- **First Order**: Fast (milliseconds to seconds)
- **Geometric**: Slower (seconds to minutes)
- **Factors**: Problem size, iteration count, system performance

### Memory Usage
- **Wire Data**: ~50KB (CSV file)
- **Geometry Arrays**: Depends on points_per_turn
- **Field Arrays**: Depends on field resolution

### Optimization Tips
- Use First Order for initial estimates
- Use Geometric for final design
- Adjust iteration counts based on accuracy needs
- Consider parallel processing for large problems

---

**Next Steps**: For practical examples, see [EXAMPLES.md](EXAMPLES.md). For installation help, see [INSTALLATION.md](INSTALLATION.md).
