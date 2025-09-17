# Examples and Tutorials

This document provides practical examples and tutorials for using the Helmholtz Coil Optimization Suite.

## Table of Contents

1. [Quick Start Examples](#quick-start-examples)
2. [Basic Usage Examples](#basic-usage-examples)
3. [Advanced Examples](#advanced-examples)
4. [Common Use Cases](#common-use-cases)
5. [Troubleshooting Examples](#troubleshooting-examples)

## Quick Start Examples

### Example 1: Basic First Order Optimization

**Goal**: Find optimal coil design for a 10cm radius coil with 50lb weight limit.

```python
from FirstOrderOptimizer import optimize_helmholtz

# Define parameters
radius = 0.1  # 10 cm
weight_limit = 50  # 50 lbs
max_power = 5000  # 5 kW

# Run optimization
result = optimize_helmholtz(
    radius_m=radius,
    weight_limit_lbs=weight_limit,
    max_power_w=max_power
)

# Check results
if result['success']:
    print("Optimization successful!")
    print(f"Optimal AWG: {result['optimal_awg']:.1f}")
    print(f"Turns per coil: {result['operating_point']['turns_per_coil']}")
    print(f"Operating current: {result['operating_point']['current_A']:.1f} A")
    print(f"Operating voltage: {result['operating_point']['voltage_V']:.1f} V")
    print(f"B-field strength: {result['max_b_field_tesla']:.4f} T")
else:
    print(f"Optimization failed: {result['message']}")
```

**Expected Output:**
```
Optimization successful!
Optimal AWG: 12.3
Turns per coil: 245
Operating current: 15.2 A
Operating voltage: 328.5 V
B-field strength: 0.0234 T
```

### Example 2: Geometric Optimization

**Goal**: Detailed optimization with specific wire gauge and power supply.

```python
from GeometryOptimizer import optimize_electromagnet_geometry

# Define power supply specifications
ps_specs = {
    'max_power': 5000,    # 5 kW
    'max_current': 50,    # 50 A
    'max_voltage': 200    # 200 V
}

# Run geometric optimization
result = optimize_electromagnet_geometry(
    power_supply_specs=ps_specs,
    wire_awg=12,          # 12 AWG wire
    base_radius=0.1,      # 10 cm radius
    weight_limit=50,      # 50 lbs
    field_point=[0, 0, 0], # Center point
    max_iterations=100
)

# Check results
if result['success']:
    print("Geometric optimization successful!")
    geom = result['optimal_geometry']
    perf = result['performance']
    
    print(f"Radial layers: {geom['radial_layers']}")
    print(f"Axial layers: {geom['axial_layers']}")
    print(f"Total turns: {perf['turns_total']}")
    print(f"B-field: {perf['b_field_magnitude']:.4f} T")
    print(f"Weight: {perf['weight']:.1f} lbs")
    print(f"Power: {perf['power']:.0f} W")
else:
    print(f"Optimization failed: {result['message']}")
```

## Basic Usage Examples

### Example 3: Electromagnet Field Simulation

**Goal**: Create a coil and calculate its magnetic field.

```python
from electromagnet import PowerSupply, Wire, Emag
import numpy as np

# Create power supply and wire
ps = PowerSupply("Test PS", 100, 10, 1000)
wire = Wire(14)  # 14 AWG wire
emag = Emag(ps, wire)

# Add turns to create Helmholtz configuration
radius = 0.1  # 10 cm radius
separation = 0.1  # 10 cm separation (optimal for Helmholtz)
emag.add_mirrored_turns(radius=radius, separation=separation)

# Define field analysis region
emag.def_field(
    x_range=(-0.2, 0.2),  # 40 cm x-range
    y_range=(-0.2, 0.2),  # 40 cm y-range
    z_range=(-0.2, 0.2),  # 40 cm z-range
    points_per_axis=20
)

# Calculate magnetic field
emag.calc_b_field()

# Get field at center
center_field = emag.b_field[0]  # First point is center
print(f"Field at center: {center_field}")
print(f"Field magnitude: {np.linalg.norm(center_field):.4f} T")

# Print coil parameters
print(f"Total turns: {emag.net_turns}")
print(f"Wire length: {emag.coil_length:.1f} m")
print(f"Weight: {emag.weight:.1f} lbs")
print(f"Power: {emag.power:.0f} W")
```

### Example 4: Parameter Sweep

**Goal**: Find optimal radius for maximum field strength.

```python
from FirstOrderOptimizer import optimize_helmholtz
import matplotlib.pyplot as plt
import numpy as np

# Define parameter ranges
radii = np.linspace(0.05, 0.2, 20)  # 5 cm to 20 cm
weight_limit = 50  # 50 lbs
max_power = 5000  # 5 kW

# Store results
results = []
fields = []

# Sweep through radii
for radius in radii:
    result = optimize_helmholtz(
        radius_m=radius,
        weight_limit_lbs=weight_limit,
        max_power_w=max_power
    )
    
    if result['success']:
        results.append(result)
        fields.append(result['max_b_field_tesla'])
    else:
        fields.append(0)

# Plot results
plt.figure(figsize=(10, 6))
plt.plot(radii*100, fields, 'b-o', linewidth=2, markersize=4)
plt.xlabel('Radius (cm)')
plt.ylabel('B-field (T)')
plt.title('B-field vs Coil Radius')
plt.grid(True)
plt.show()

# Find optimal radius
optimal_idx = np.argmax(fields)
optimal_radius = radii[optimal_idx]
optimal_field = fields[optimal_idx]

print(f"Optimal radius: {optimal_radius*100:.1f} cm")
print(f"Maximum B-field: {optimal_field:.4f} T")
```

## Advanced Examples

### Example 5: Custom Coil Geometry

**Goal**: Create a custom coil geometry and analyze its field.

```python
from electromagnet import PowerSupply, Wire, Emag
import numpy as np

# Create electromagnet
ps = PowerSupply("Custom PS", 200, 20, 4000)
wire = Wire(12)
emag = Emag(ps, wire)

# Create custom geometry - two separate coils
# First coil at z = +0.05 m
emag.add_turn(center=np.array([0, 0, 0.05]), radius=0.1, geometry_index=1)
emag.add_turn(center=np.array([0, 0, 0.05]), radius=0.1, geometry_index=1)

# Second coil at z = -0.05 m
emag.add_turn(center=np.array([0, 0, -0.05]), radius=0.1, geometry_index=2)
emag.add_turn(center=np.array([0, 0, -0.05]), radius=0.1, geometry_index=2)

# Define field analysis
emag.def_field(
    x_range=(0, 0),      # Single point at x=0
    y_range=(0, 0),      # Single point at y=0
    z_range=(-0.1, 0.1), # Line along z-axis
    points_per_axis=50
)

# Calculate field
emag.calc_b_field()

# Plot field along z-axis
z_coords = emag.field[:, 2]
bz_values = emag.b_field[:, 2]  # Z-component of field

import matplotlib.pyplot as plt
plt.figure(figsize=(10, 6))
plt.plot(z_coords*100, bz_values*1000, 'b-', linewidth=2)
plt.xlabel('Z position (cm)')
plt.ylabel('Bz (mT)')
plt.title('Magnetic Field Along Z-axis')
plt.grid(True)
plt.show()

print(f"Field at center: {emag.b_field[25]:.4f} T")
print(f"Total turns: {emag.net_turns}")
```

### Example 6: Optimization with Constraints

**Goal**: Optimize with specific current and voltage constraints.

```python
from FirstOrderOptimizer import optimize_helmholtz

# Define parameters
radius = 0.125  # 5 inch radius
weight_limit = 75  # 75 lbs
max_power = 10000  # 10 kW

# Run optimization with fixed current constraint
result_current = optimize_helmholtz(
    radius_m=radius,
    weight_limit_lbs=weight_limit,
    max_power_w=max_power,
    fixed_current=50  # Fixed at 50 A
)

# Run optimization with fixed voltage constraint
result_voltage = optimize_helmholtz(
    radius_m=radius,
    weight_limit_lbs=weight_limit,
    max_power_w=max_power,
    fixed_voltage=100  # Fixed at 100 V
)

# Compare results
print("=== Fixed Current (50 A) ===")
if result_current['success']:
    op = result_current['operating_point']
    print(f"Voltage: {op['voltage_V']:.1f} V")
    print(f"Power: {op['power_W']:.0f} W")
    print(f"B-field: {result_current['max_b_field_tesla']:.4f} T")
    print(f"Wire gauge: {result_current['optimal_awg']:.1f} AWG")

print("\n=== Fixed Voltage (100 V) ===")
if result_voltage['success']:
    op = result_voltage['operating_point']
    print(f"Current: {op['current_A']:.1f} A")
    print(f"Power: {op['power_W']:.0f} W")
    print(f"B-field: {result_voltage['max_b_field_tesla']:.4f} T")
    print(f"Wire gauge: {result_voltage['optimal_awg']:.1f} AWG")
```

## Common Use Cases

### Example 7: Research Magnet Design

**Goal**: Design a high-field research magnet.

```python
from FirstOrderOptimizer import optimize_helmholtz
from GeometryOptimizer import optimize_electromagnet_geometry

# High-field research magnet parameters
radius = 0.05  # 5 cm radius (small for high field)
weight_limit = 100  # 100 lbs
max_power = 20000  # 20 kW

# First order optimization
print("=== First Order Optimization ===")
result_fo = optimize_helmholtz(
    radius_m=radius,
    weight_limit_lbs=weight_limit,
    max_power_w=max_power
)

if result_fo['success']:
    print(f"Optimal AWG: {result_fo['optimal_awg']:.1f}")
    print(f"B-field: {result_fo['max_b_field_tesla']:.4f} T")
    
    # Use results for geometric optimization
    ps_specs = {
        'max_power': max_power,
        'max_current': result_fo['operating_point']['current_A'],
        'max_voltage': result_fo['operating_point']['voltage_V']
    }
    
    print("\n=== Geometric Optimization ===")
    result_geo = optimize_electromagnet_geometry(
        power_supply_specs=ps_specs,
        wire_awg=int(result_fo['optimal_awg']),
        base_radius=radius,
        weight_limit=weight_limit,
        field_point=[0, 0, 0],
        max_iterations=200
    )
    
    if result_geo['success']:
        perf = result_geo['performance']
        print(f"B-field: {perf['b_field_magnitude']:.4f} T")
        print(f"Weight: {perf['weight']:.1f} lbs")
        print(f"Power: {perf['power']:.0f} W")
```

### Example 8: Educational Demonstration

**Goal**: Demonstrate Helmholtz coil principles.

```python
from electromagnet import PowerSupply, Wire, Emag
import numpy as np
import matplotlib.pyplot as plt

# Create demonstration coil
ps = PowerSupply("Demo PS", 50, 5, 250)
wire = Wire(16)  # 16 AWG wire
emag = Emag(ps, wire)

# Create Helmholtz configuration
radius = 0.1  # 10 cm radius
separation = radius  # Optimal Helmholtz separation
emag.add_mirrored_turns(radius=radius, separation=separation)

# Add more turns for stronger field
for i in range(4):  # 5 turns total per coil
    emag.add_mirrored_turns(radius=radius, separation=separation)

# Define field analysis
emag.def_field(
    x_range=(-0.15, 0.15),  # 30 cm x-range
    y_range=(-0.15, 0.15),  # 30 cm y-range
    z_range=(-0.15, 0.15),  # 30 cm z-range
    points_per_axis=30
)

# Calculate field
emag.calc_b_field()

# Create 3D visualization
fig = plt.figure(figsize=(12, 10))
ax = fig.add_subplot(111, projection='3d')

# Plot coil geometry
if emag.geometry_1.size > 0:
    ax.plot(emag.geometry_1[:, 0], emag.geometry_1[:, 1], emag.geometry_1[:, 2], 
            'b-', linewidth=2, label='Coil 1')
if emag.geometry_2.size > 0:
    ax.plot(emag.geometry_2[:, 0], emag.geometry_2[:, 1], emag.geometry_2[:, 2], 
            'r-', linewidth=2, label='Coil 2')

# Plot field vectors (reduced density)
step = max(1, len(emag.field) // 100)
ax.quiver(emag.field[::step, 0], emag.field[::step, 1], emag.field[::step, 2],
          emag.b_field[::step, 0], emag.b_field[::step, 1], emag.b_field[::step, 2],
          length=0.02, normalize=True, color='green', alpha=0.6, label='Magnetic Field')

ax.set_xlabel('X (m)')
ax.set_ylabel('Y (m)')
ax.set_zlabel('Z (m)')
ax.set_title('Helmholtz Coil Magnetic Field')
ax.legend()
plt.show()

print(f"Total turns: {emag.net_turns}")
print(f"Field at center: {np.linalg.norm(emag.b_field[0]):.4f} T")
print(f"Power consumption: {emag.power:.0f} W")
```

## Troubleshooting Examples

### Example 9: Handling Optimization Failures

**Goal**: Demonstrate how to handle failed optimizations.

```python
from FirstOrderOptimizer import optimize_helmholtz

# Try optimization with unrealistic constraints
result = optimize_helmholtz(
    radius_m=0.1,
    weight_limit_lbs=1,    # Very low weight limit
    max_power_w=100       # Very low power limit
)

if not result['success']:
    print(f"Optimization failed: {result['message']}")
    
    # Try with relaxed constraints
    print("\nTrying with relaxed constraints...")
    result_relaxed = optimize_helmholtz(
        radius_m=0.1,
        weight_limit_lbs=10,   # Increased weight
        max_power_w=1000      # Increased power
    )
    
    if result_relaxed['success']:
        print("Relaxed optimization successful!")
        print(f"B-field: {result_relaxed['max_b_field_tesla']:.4f} T")
    else:
        print(f"Still failed: {result_relaxed['message']}")
```

### Example 10: Parameter Validation

**Goal**: Validate input parameters before optimization.

```python
def validate_parameters(radius, weight, power, current=None, voltage=None, awg=None):
    """Validate optimization parameters."""
    errors = []
    
    # Check basic parameters
    if radius <= 0:
        errors.append("Radius must be positive")
    if weight <= 0:
        errors.append("Weight limit must be positive")
    if power <= 0:
        errors.append("Power limit must be positive")
    
    # Check optional parameters
    if current is not None and current <= 0:
        errors.append("Current must be positive")
    if voltage is not None and voltage <= 0:
        errors.append("Voltage must be positive")
    if awg is not None and (awg < 6 or awg > 56):
        errors.append("AWG must be between 6 and 56")
    
    return errors

# Test validation
test_params = {
    'radius': 0.1,
    'weight': 50,
    'power': 5000,
    'current': 10,
    'voltage': 100,
    'awg': 14
}

errors = validate_parameters(**test_params)
if errors:
    print("Validation errors:")
    for error in errors:
        print(f"  - {error}")
else:
    print("All parameters valid!")
    
    # Proceed with optimization
    result = optimize_helmholtz(
        radius_m=test_params['radius'],
        weight_limit_lbs=test_params['weight'],
        max_power_w=test_params['power'],
        fixed_current=test_params['current'],
        fixed_voltage=test_params['voltage'],
        fixed_awg=test_params['awg']
    )
    
    if result['success']:
        print("Optimization successful!")
    else:
        print(f"Optimization failed: {result['message']}")
```

## Running the Examples

### Prerequisites
1. Install the required packages (see [INSTALLATION.md](INSTALLATION.md))
2. Ensure you're in the correct directory
3. Have the MWS_wire_data.csv file in the src/ directory

### Running Individual Examples
```bash
# Save example code to a file
python example_script.py

# Or run interactively
python -c "exec(open('example_script.py').read())"
```

### GUI Examples
For GUI-based examples, run the main application:
```bash
python src/run_helm_opt_GUI.py
```

Then follow the examples in the [User Guide](USER_GUIDE.md).

---

**Next Steps**: 
- Try the examples above
- Modify parameters to explore different designs
- Use the [API Reference](API_REFERENCE.md) for detailed function documentation
- Check the [User Guide](USER_GUIDE.md) for GUI usage
