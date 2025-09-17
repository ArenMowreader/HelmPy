#!/usr/bin/env python3
"""
Helmholtz Coil Geometry Builder and Visualizer

This script demonstrates how to build and analyze Helmholtz coil geometries
using the electromagnet simulation classes. It provides a step-by-step
introduction to coil design and field analysis.

Author: Based on original work by Aren Mowreader
Date: 2024-2025
"""

import sys
import os
sys.path.append('src')

from electromagnet import PowerSupply, Wire, Emag
import numpy as np
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D

def print_header(title):
    """Print a formatted header for sections."""
    print("\n" + "="*60)
    print(f" {title}")
    print("="*60)

def print_step(step_num, description):
    """Print a formatted step description."""
    print(f"\nStep {step_num}: {description}")
    print("-" * 40)

def create_helmholtz_coil_demo():
    """
    Main function to demonstrate Helmholtz coil geometry building and analysis.
    """
    print_header("HELMHOLTZ COIL GEOMETRY BUILDER")
    print("This demo will show you how to:")
    print("1. Set up power supply and wire specifications")
    print("2. Build a Helmholtz coil geometry")
    print("3. Analyze the magnetic field")
    print("4. Visualize the results")
    
    # Step 1: Setup Power Supply and Wire
    print_step(1, "Setting up Power Supply and Wire Specifications")
    
    # Create a realistic power supply
    power_supply = PowerSupply(
        name="Research Power Supply",
        max_voltage=100,    # 100V maximum
        max_current=20,     # 20A maximum  
        max_power=2000      # 2kW maximum
    )
    
    # Create 14 AWG wire (good balance of current capacity and flexibility)
    wire = Wire(AWG=14)
    
    print(f"✓ Power Supply: {power_supply.name}")
    print(f"  - Max Voltage: {power_supply.max_voltage} V")
    print(f"  - Max Current: {power_supply.max_current} A")
    print(f"  - Max Power: {power_supply.max_power} W")
    
    print(f"✓ Wire: AWG {wire.AWG}")
    print(f"  - Diameter: {wire.diameter_nom_m*1000:.2f} mm")
    print(f"  - Resistance: {wire.ohms_per_meter:.4f} Ω/m")
    print(f"  - Weight: {wire.lbs_per_meter:.4f} lbs/m")
    
    # Step 2: Create Electromagnet Object
    print_step(2, "Creating Electromagnet Object")
    
    emag = Emag(power_supply=power_supply, wire=wire)
    print("✓ Electromagnet object created")
    print("  - Ready for geometry definition")
    print("  - Ready for field analysis")
    
    # Step 3: Define Coil Parameters
    print_step(3, "Defining Coil Parameters")
    
    # Coil specifications
    coil_radius = 0.1  # 10 cm radius
    coil_separation = coil_radius  # Optimal Helmholtz separation
    turns_per_coil = 10  # Number of turns per coil
    
    print(f"✓ Coil Parameters:")
    print(f"  - Radius: {coil_radius*100:.1f} cm")
    print(f"  - Separation: {coil_separation*100:.1f} cm")
    print(f"  - Turns per coil: {turns_per_coil}")
    print(f"  - Total turns: {turns_per_coil * 2}")
    
    # Step 4: Build Helmholtz Coil Geometry
    print_step(4, "Building Helmholtz Coil Geometry")
    
    print("Adding turns to create Helmholtz configuration...")
    
    # Add turns to create the Helmholtz coil pair
    for i in range(turns_per_coil):
        # Add mirrored turns (one for each coil)
        emag.add_mirrored_turns(
            radius=coil_radius,
            separation=coil_separation,
            center=np.array([0, 0, 0]),
            points_per_turn=100  # High resolution for smooth visualization
        )
        print(f"  Added turn pair {i+1}/{turns_per_coil}")
    
    print(f"✓ Geometry complete!")
    print(f"  - Total turns: {emag.net_turns}")
    print(f"  - Coil 1 turns: {emag.geometry_1_turns}")
    print(f"  - Coil 2 turns: {emag.geometry_2_turns}")
    
    # Step 5: Calculate Coil Parameters
    print_step(5, "Calculating Coil Parameters")
    
    # Update all parameters
    emag.update_parameters()
    
    print(f"✓ Coil Analysis Complete:")
    print(f"  - Wire length: {emag.coil_length:.1f} m")
    print(f"  - Total weight: {emag.weight:.2f} lbs")
    print(f"  - Resistance: {emag.resistance:.2f} Ω")
    print(f"  - Operating current: {emag.current:.2f} A")
    print(f"  - Operating voltage: {emag.voltage:.2f} V")
    print(f"  - Power consumption: {emag.power:.0f} W")
    
    # Step 6: Define Field Analysis Region
    print_step(6, "Defining Field Analysis Region")
    
    # Define a 3D field region around the coils
    field_size = coil_radius * 3  # 3x coil radius
    emag.def_field(
        x_range=(-field_size, field_size),
        y_range=(-field_size, field_size), 
        z_range=(-field_size, field_size),
        points_per_axis=15  # 15x15x15 = 3375 points
    )
    
    print(f"✓ Field analysis region defined:")
    print(f"  - Region size: {field_size*100:.1f} cm cube")
    print(f"  - Analysis points: {emag.field.shape[0]}")
    
    # Step 7: Calculate Magnetic Field
    print_step(7, "Calculating Magnetic Field")
    
    print("Computing magnetic field using Biot-Savart law...")
    emag.calc_b_field()
    
    # Calculate field statistics
    field_magnitudes = np.linalg.norm(emag.b_field, axis=1)
    center_field = field_magnitudes[0]  # Field at origin
    max_field = np.max(field_magnitudes)
    avg_field = np.mean(field_magnitudes)
    
    print(f"✓ Field calculation complete!")
    print(f"  - Field at center: {center_field:.4f} T")
    print(f"  - Maximum field: {max_field:.4f} T")
    print(f"  - Average field: {avg_field:.4f} T")
    
    # Step 8: Visualize Results
    print_step(8, "Creating Visualizations")
    
    # Create comprehensive visualization
    create_comprehensive_visualization(emag, coil_radius, coil_separation)
    
    # Step 9: Summary
    print_step(9, "Summary")
    
    print("✓ Helmholtz coil analysis complete!")
    print(f"\nKey Results:")
    print(f"  - Coil radius: {coil_radius*100:.1f} cm")
    print(f"  - Total turns: {emag.net_turns}")
    print(f"  - Field at center: {center_field:.4f} T")
    print(f"  - Power consumption: {emag.power:.0f} W")
    print(f"  - Total weight: {emag.weight:.2f} lbs")
    
    print(f"\nThis demonstrates a complete Helmholtz coil design process!")
    print(f"You can modify the parameters above to explore different designs.")

def create_comprehensive_visualization(emag, coil_radius, coil_separation):
    """
    Create comprehensive visualizations of the Helmholtz coil geometry and field.
    """
    # Create figure with multiple subplots
    fig = plt.figure(figsize=(16, 12))
    
    # 3D Coil Geometry Plot
    ax1 = fig.add_subplot(221, projection='3d')
    
    # Plot coil geometry
    if emag.geometry_1.size > 0:
        ax1.plot(emag.geometry_1[:, 0], emag.geometry_1[:, 1], emag.geometry_1[:, 2], 
                'b-', linewidth=2, label='Coil 1', alpha=0.8)
    if emag.geometry_2.size > 0:
        ax1.plot(emag.geometry_2[:, 0], emag.geometry_2[:, 1], emag.geometry_2[:, 2], 
                'r-', linewidth=2, label='Coil 2', alpha=0.8)
    
    ax1.set_xlabel('X (m)')
    ax1.set_ylabel('Y (m)')
    ax1.set_zlabel('Z (m)')
    ax1.set_title('Helmholtz Coil Geometry')
    ax1.legend()
    ax1.set_box_aspect([1, 1, 1])
    
    # Field Magnitude along Z-axis
    ax2 = fig.add_subplot(222)
    
    # Extract field along z-axis (x=0, y=0)
    z_coords = emag.field[:, 2]
    field_magnitudes = np.linalg.norm(emag.b_field, axis=1)
    
    # Find points on z-axis
    z_axis_mask = (np.abs(emag.field[:, 0]) < 0.001) & (np.abs(emag.field[:, 1]) < 0.001)
    z_axis_coords = emag.field[z_axis_mask, 2]
    z_axis_fields = field_magnitudes[z_axis_mask]
    
    # Sort for plotting
    sort_idx = np.argsort(z_axis_coords)
    ax2.plot(z_axis_coords[sort_idx]*100, z_axis_fields[sort_idx]*1000, 'b-', linewidth=2)
    ax2.axvline(x=0, color='k', linestyle='--', alpha=0.5, label='Center')
    ax2.axvline(x=coil_separation/2*100, color='r', linestyle='--', alpha=0.5, label='Coil 1')
    ax2.axvline(x=-coil_separation/2*100, color='r', linestyle='--', alpha=0.5, label='Coil 2')
    ax2.set_xlabel('Z Position (cm)')
    ax2.set_ylabel('B-field (mT)')
    ax2.set_title('Field Along Z-axis')
    ax2.grid(True)
    ax2.legend()
    
    # Field in XY-plane at z=0
    ax3 = fig.add_subplot(223)
    
    # Find points in xy-plane at z=0
    xy_plane_mask = np.abs(emag.field[:, 2]) < 0.001
    if np.any(xy_plane_mask):
        xy_coords = emag.field[xy_plane_mask, :2]
        xy_fields = field_magnitudes[xy_plane_mask]
        
        # Create contour plot
        x_unique = np.unique(xy_coords[:, 0])
        y_unique = np.unique(xy_coords[:, 1])
        X, Y = np.meshgrid(x_unique, y_unique)
        
        # Interpolate field values
        from scipy.interpolate import griddata
        Z = griddata(xy_coords, xy_fields, (X, Y), method='cubic')
        
        contour = ax3.contourf(X*100, Y*100, Z*1000, levels=20, cmap='viridis')
        ax3.set_xlabel('X Position (cm)')
        ax3.set_ylabel('Y Position (cm)')
        ax3.set_title('Field in XY-plane (z=0)')
        plt.colorbar(contour, ax=ax3, label='B-field (mT)')
    
    # Field vectors in 3D
    ax4 = fig.add_subplot(224, projection='3d')
    
    # Plot coil geometry
    if emag.geometry_1.size > 0:
        ax4.plot(emag.geometry_1[:, 0], emag.geometry_1[:, 1], emag.geometry_1[:, 2], 
                'b-', linewidth=3, alpha=0.8)
    if emag.geometry_2.size > 0:
        ax4.plot(emag.geometry_2[:, 0], emag.geometry_2[:, 1], emag.geometry_2[:, 2], 
                'r-', linewidth=3, alpha=0.8)
    
    # Plot field vectors (reduced density for clarity)
    step = max(1, len(emag.field) // 200)  # Show max 200 vectors
    ax4.quiver(emag.field[::step, 0], emag.field[::step, 1], emag.field[::step, 2],
              emag.b_field[::step, 0], emag.b_field[::step, 1], emag.b_field[::step, 2],
              length=0.02, normalize=True, color='green', alpha=0.6, label='Magnetic Field')
    
    ax4.set_xlabel('X (m)')
    ax4.set_ylabel('Y (m)')
    ax4.set_zlabel('Z (m)')
    ax4.set_title('3D Field Visualization')
    ax4.legend()
    ax4.set_box_aspect([1, 1, 1])
    
    plt.tight_layout()
    plt.show()
    
    # Create additional analysis plots
    create_parameter_analysis_plots(emag)

def create_parameter_analysis_plots(emag):
    """
    Create plots showing coil parameters and performance metrics.
    """
    fig, axes = plt.subplots(2, 2, figsize=(12, 10))
    fig.suptitle('Coil Parameter Analysis', fontsize=16)
    
    # Field magnitude distribution
    field_magnitudes = np.linalg.norm(emag.b_field, axis=1)
    axes[0, 0].hist(field_magnitudes*1000, bins=30, alpha=0.7, color='blue', edgecolor='black')
    axes[0, 0].set_xlabel('B-field Magnitude (mT)')
    axes[0, 0].set_ylabel('Frequency')
    axes[0, 0].set_title('Field Magnitude Distribution')
    axes[0, 0].grid(True, alpha=0.3)
    
    # Field components at center
    center_field = emag.b_field[0]  # Field at origin
    components = ['Bx', 'By', 'Bz']
    values = [center_field[0], center_field[1], center_field[2]]
    colors = ['red', 'green', 'blue']
    
    bars = axes[0, 1].bar(components, [v*1000 for v in values], color=colors, alpha=0.7)
    axes[0, 1].set_ylabel('Field Component (mT)')
    axes[0, 1].set_title('Field Components at Center')
    axes[0, 1].grid(True, alpha=0.3)
    
    # Add value labels on bars
    for bar, value in zip(bars, values):
        height = bar.get_height()
        axes[0, 1].text(bar.get_x() + bar.get_width()/2., height,
                       f'{value*1000:.2f}', ha='center', va='bottom')
    
    # Coil geometry statistics
    stats_data = {
        'Total Turns': emag.net_turns,
        'Coil 1 Turns': emag.geometry_1_turns,
        'Coil 2 Turns': emag.geometry_2_turns,
        'Wire Length (m)': emag.coil_length,
        'Weight (lbs)': emag.weight,
        'Resistance (Ω)': emag.resistance
    }
    
    # Create a text summary
    stats_text = "Coil Statistics:\n\n"
    for key, value in stats_data.items():
        if isinstance(value, float):
            stats_text += f"{key}: {value:.2f}\n"
        else:
            stats_text += f"{key}: {value}\n"
    
    stats_text += f"\nOperating Point:\n"
    stats_text += f"Current: {emag.current:.2f} A\n"
    stats_text += f"Voltage: {emag.voltage:.2f} V\n"
    stats_text += f"Power: {emag.power:.0f} W\n"
    
    axes[1, 0].text(0.05, 0.95, stats_text, transform=axes[1, 0].transAxes, 
                   fontsize=10, verticalalignment='top', fontfamily='monospace',
                   bbox=dict(boxstyle='round', facecolor='lightgray', alpha=0.8))
    axes[1, 0].set_xlim(0, 1)
    axes[1, 0].set_ylim(0, 1)
    axes[1, 0].axis('off')
    axes[1, 0].set_title('Coil Summary')
    
    # Field uniformity analysis
    center_field_mag = np.linalg.norm(center_field)
    field_variation = np.std(field_magnitudes) / np.mean(field_magnitudes) * 100
    
    uniformity_data = {
        'Center Field (mT)': center_field_mag * 1000,
        'Max Field (mT)': np.max(field_magnitudes) * 1000,
        'Min Field (mT)': np.min(field_magnitudes) * 1000,
        'Field Variation (%)': field_variation
    }
    
    uniformity_text = "Field Analysis:\n\n"
    for key, value in uniformity_data.items():
        if isinstance(value, float):
            uniformity_text += f"{key}: {value:.2f}\n"
        else:
            uniformity_text += f"{key}: {value}\n"
    
    axes[1, 1].text(0.05, 0.95, uniformity_text, transform=axes[1, 1].transAxes, 
                   fontsize=10, verticalalignment='top', fontfamily='monospace',
                   bbox=dict(boxstyle='round', facecolor='lightblue', alpha=0.8))
    axes[1, 1].set_xlim(0, 1)
    axes[1, 1].set_ylim(0, 1)
    axes[1, 1].axis('off')
    axes[1, 1].set_title('Field Analysis')
    
    plt.tight_layout()
    plt.show()

def main():
    """
    Main function to run the Helmholtz coil demonstration.
    """
    try:
        create_helmholtz_coil_demo()
    except Exception as e:
        print(f"\n❌ Error occurred: {e}")
        print("Please check that all required modules are installed and accessible.")
        print("Make sure you're running from the correct directory.")
        return False
    
    return True

if __name__ == "__main__":
    print("Starting Helmholtz Coil Geometry Builder...")
    success = main()
    
    if success:
        print("\n✅ Demo completed successfully!")
        print("You can modify the parameters in the script to explore different designs.")
    else:
        print("\n❌ Demo failed. Please check the error messages above.")
