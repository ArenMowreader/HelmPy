# User Guide

This guide will help you use the Helmholtz Coil Optimization Suite effectively. 
The application provides two main optimization stages and an intuitive graphical interface.

## Table of Contents

1. [Getting Started](#getting-started)
2. [First Order Optimization](#first-order-optimization)
3. [Geometric Optimization](#geometric-optimization)
4. [Understanding Results](#understanding-results)
5. [Tips and Best Practices](#tips-and-best-practices)
6. [Troubleshooting](#troubleshooting)

## Getting Started

### Launching the Application

1. **Open Terminal/Command Prompt**
2. **Navigate to Project Directory**
   ```bash
   cd HelmPRO
   ```
3. **Run the Application**
   ```bash
   python src/run_helm_opt_GUI.py
   ```

The GUI should open with two main tabs: "First Order Optimization" and "Geometric Optimization".

### Interface Overview

The application features a clean, tabbed interface with:
- **Left Panel**: Input parameters and controls
- **Right Panel**: Results display and directions
- **Tab Navigation**: Switch between optimization stages

## First Order Optimization

### Purpose
First Order Optimization provides quick, analytical estimates of optimal coil parameters. It's ideal for:
- Initial design exploration
- Quick feasibility studies
- Parameter sensitivity analysis

### Required Parameters

#### Weight Limit (lbs)
- **Description**: Maximum weight for a single coil
- **Range**: 1-1000 lbs (typical: 10-100 lbs)
- **Example**: 75 lbs

#### Radius (m)
- **Description**: Coil radius in meters
- **Range**: 0.01-1.0 m (typical: 0.05-0.5 m)
- **Example**: 0.125 m (5 inches)

#### Max Power (W)
- **Description**: Maximum power budget
- **Range**: 100-100000 W (typical: 1000-10000 W)
- **Example**: 10000 W

### Optional Parameters

These parameters can be left blank for optimization or specified to fix them:

#### Max Current (A)
- **Description**: Maximum current capability
- **Range**: 1-1000 A
- **Leave blank**: To optimize for current

#### Max Voltage (V)
- **Description**: Maximum voltage capability
- **Range**: 1-1000 V
- **Leave blank**: To optimize for voltage

#### Wire Gauge (AWG)
- **Description**: American Wire Gauge size
- **Range**: 6-56 AWG
- **Leave blank**: To optimize for wire gauge

### Running First Order Optimization

1. **Enter Required Parameters**
   - Fill in Weight Limit, Radius, and Max Power
   
2. **Set Optional Parameters** (if desired)
   - Leave blank to optimize these parameters
   - Fill in to fix these parameters during optimization

3. **Click "Run Optimization"**
   - The optimization will run in the background
   - Progress will be shown in the results area

4. **Review Results**
   - Optimal wire specifications
   - Operating point (current, voltage, power)
   - Performance metrics

### First Order Results Interpretation

#### Wire Specification
- **AWG Size**: Recommended wire gauge
- **Note**: Use the closest standard AWG size

#### Operating Point
- **Turns per Coil**: Number of wire turns
- **Operating Current**: Required current (A)
- **Operating Voltage**: Required voltage (V)
- **Operating Power**: Power consumption (W)
- **Weight**: Single coil and total weight (lbs)
- **Wire Length**: Total wire length (m)

#### Performance
- **Maximum B-field**: Peak magnetic field strength (T)

## Geometric Optimization

### Purpose
Geometric Optimization provides detailed analysis considering:
- Actual coil geometry and wire specifications
- Finite element field calculations
- More accurate performance predictions

### Required Parameters

All parameters are required for geometric optimization:

#### Weight Limit (lbs)
- **Description**: Maximum weight for a single coil
- **Same as First Order**: Use same value for consistency

#### Radius (m)
- **Description**: Coil radius in meters
- **Same as First Order**: Use same value for consistency

#### Max Power (W)
- **Description**: Maximum power budget
- **Same as First Order**: Use same value for consistency

#### Max Current (A)
- **Description**: Maximum current capability
- **Typical Range**: 10-100 A
- **Example**: 100 A

#### Max Voltage (V)
- **Description**: Maximum voltage capability
- **Typical Range**: 10-1000 V
- **Example**: 100 V

#### Wire Gauge (AWG)
- **Description**: American Wire Gauge size
- **Range**: 6-56 AWG
- **Example**: 14 AWG

### Running Geometric Optimization

1. **Enter All Parameters**
   - All fields must be filled
   - Use "Sync to First Order" to copy values from First Order results

2. **Click "Run Geometric Optimization"**
   - More detailed optimization process
   - May take longer than First Order

3. **Review Detailed Results**
   - Optimal geometry configuration
   - Detailed performance analysis

### Geometric Results Interpretation

#### Optimal Geometry
- **Radial Layers**: Number of layers in radial direction
- **Radial Depth**: Total radial thickness (mm)
- **Outside Radius**: Outer radius of coil (mm)
- **Axial Layers**: Number of layers in axial direction
- **Axial Height**: Total axial height (mm)
- **Total Turns**: Total number of turns per coil

#### Performance
- **B-field**: Magnetic field strength at center (T)
- **Weight**: Total weight for both coils (lbs)
- **Power**: Operating power (W)
- **Current**: Operating current (A)
- **Voltage**: Operating voltage (V)
- **Wire Length**: Total wire length (m)

#### Optimization Info
- **Global Iterations**: Number of global optimization steps
- **Local Iterations**: Number of local optimization steps
- **Total Evaluations**: Total function evaluations

## Understanding Results

### Key Metrics

#### Magnetic Field Strength
- **Units**: Tesla (T)
- **Typical Range**: 0.001-1.0 T
- **Higher is Better**: For most applications

#### Weight
- **Single Coil**: Weight of one coil
- **Both Coils**: Total weight for Helmholtz pair
- **Constraint**: Must be within specified limit

#### Power Consumption
- **Units**: Watts (W)
- **Constraint**: Must be within power budget
- **Efficiency**: Higher field per watt is better

#### Wire Specifications
- **AWG**: Wire gauge (lower number = thicker wire)
- **Length**: Total wire length needed
- **Resistance**: Wire resistance affects power consumption

### Comparing First Order vs Geometric Results

| Aspect | First Order | Geometric |
|--------|-------------|-----------|
| **Speed** | Fast | Slower |
| **Accuracy** | Approximate | High |
| **Geometry** | Simplified | Detailed |
| **Use Case** | Initial design | Final design |

## Tips and Best Practices

### Parameter Selection

#### Weight Limits
- **Start Conservative**: Use lower weight limits initially
- **Consider Mounting**: Account for coil support structure
- **Safety Factor**: Leave margin for manufacturing variations

#### Power Budget
- **Power Supply**: Match to available power supplies
- **Cooling**: Consider heat dissipation requirements
- **Efficiency**: Higher power doesn't always mean better performance

#### Wire Gauge
- **Current Density**: Thicker wire (lower AWG) for higher current
- **Manufacturing**: Consider wire availability and handling
- **Cost**: Thicker wire is more expensive

### Optimization Strategy

1. **Start with First Order**
   - Get initial estimates
   - Explore parameter space
   - Identify promising regions

2. **Refine with Geometric**
   - Use First Order results as starting point
   - Fine-tune parameters
   - Get accurate performance predictions

3. **Iterate if Needed**
   - Adjust constraints based on results
   - Try different parameter combinations
   - Use sync buttons to maintain consistency

### Common Workflows

#### Quick Feasibility Study
1. Enter basic parameters (weight, radius, power)
2. Run First Order Optimization
3. Review results for feasibility

#### Detailed Design
1. Run First Order Optimization
2. Sync results to Geometric Optimization
3. Run Geometric Optimization
4. Analyze detailed results

#### Parameter Sweep
1. Fix most parameters
2. Vary one parameter systematically
3. Compare results to find optimum

## Troubleshooting

### Common Issues

#### Optimization Fails
- **Check Parameters**: Ensure all values are positive and reasonable
- **Reduce Constraints**: Try less restrictive limits
- **Check Wire Gauge**: Ensure AWG is within valid range (6-56)

#### Unrealistic Results
- **Verify Units**: Check that units are correct (m vs mm, lbs vs kg)
- **Check Constraints**: Ensure constraints are physically reasonable
- **Review Wire Data**: Verify wire specifications are appropriate

#### GUI Issues
- **Restart Application**: Close and reopen if GUI becomes unresponsive
- **Check Console**: Look for error messages in terminal
- **Clear Results**: Use "Clear Results" button to reset

#### Performance Issues
- **Reduce Parameters**: Use fewer optimization iterations
- **Close Other Apps**: Free up system resources
- **Use First Order**: For quick estimates when detailed analysis isn't needed

### Getting Help

If you encounter issues:

1. **Check This Guide**: Review relevant sections
2. **Verify Installation**: Ensure all dependencies are installed
3. **Check Parameters**: Verify input values are reasonable
4. **Review Error Messages**: Look for specific error information
5. **Contact Support**: Reach out to the development team

---

**Next Steps**: For technical details, see the [API Reference](API_REFERENCE.md). For examples and tutorials, see [EXAMPLES.md](EXAMPLES.md).
