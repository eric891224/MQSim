#!/usr/bin/env python3
"""
Visualization script for SSD erase count statistics.
Reads erase_counts.csv and creates bar charts for selected planes.
"""

import matplotlib.pyplot as plt
import pandas as pd
import sys

def visualize_erase_counts(csv_file='erase_counts.csv', plane_id=None):
    """
    Visualize erase counts from CSV file.
    
    Args:
        csv_file: Path to the CSV file containing erase count data
        plane_id: Specific plane to visualize (None = visualize all planes)
    """
    try:
        # Read the CSV file
        data = pd.read_csv(csv_file)
        print(f"Loaded data from {csv_file}")
        print(f"Total blocks: {len(data)}")
        print(f"Number of planes: {data['PlaneID'].max() + 1}\n")
    except FileNotFoundError:
        print(f"Error: {csv_file} not found!")
        print("Make sure you have run the MQSim simulation first.")
        sys.exit(1)
    except Exception as e:
        print(f"Error reading CSV file: {e}")
        sys.exit(1)
    
    # If specific plane requested, visualize just that plane
    if plane_id is not None:
        plane_data = data[data['PlaneID'] == plane_id]
        if plane_data.empty:
            print(f"Error: Plane {plane_id} not found!")
            sys.exit(1)
        
        plt.figure(figsize=(14, 6))
        plt.bar(plane_data['BlockID'], plane_data['EraseCount'], color='steelblue', alpha=0.7)
        plt.xlabel('Block ID', fontsize=12)
        plt.ylabel('Erase Count', fontsize=12)
        plt.title(f'Erase Counts for Plane {plane_id}', fontsize=14, fontweight='bold')
        plt.grid(axis='y', alpha=0.3)
        plt.tight_layout()
        
        output_file = f'erase_counts_plane_{plane_id}.png'
        plt.savefig(output_file, dpi=300, bbox_inches='tight')
        print(f"Saved chart to {output_file}")
        plt.show()
    else:
        # Visualize all planes
        num_planes = data['PlaneID'].max() + 1
        
        # Create subplots for each plane
        cols = 2
        rows = (num_planes + cols - 1) // cols
        
        fig, axes = plt.subplots(rows, cols, figsize=(16, 5 * rows))
        axes = axes.flatten()
        
        for plane_id in range(num_planes):
            plane_data = data[data['PlaneID'] == plane_id]
            ax = axes[plane_id]
            ax.bar(plane_data['BlockID'], plane_data['EraseCount'], color='steelblue', alpha=0.7)
            ax.set_xlabel('Block ID')
            ax.set_ylabel('Erase Count')
            ax.set_title(f'Plane {plane_id}', fontweight='bold')
            ax.grid(axis='y', alpha=0.3)
        
        # Hide unused subplots
        for i in range(num_planes, len(axes)):
            axes[i].axis('off')
        
        plt.tight_layout()
        plt.savefig('erase_counts_all_planes.png', dpi=300, bbox_inches='tight')
        print("Saved chart to erase_counts_all_planes.png")
        plt.show()

def print_statistics(csv_file='erase_counts.csv'):
    """Print statistics from the erase count data."""
    try:
        data = pd.read_csv(csv_file)
        
        print("=" * 60)
        print("Erase Count Statistics")
        print("=" * 60)
        print(f"Overall average erase count: {data['EraseCount'].mean():.2f}")
        print(f"Maximum erase count: {data['EraseCount'].max()}")
        print(f"Minimum erase count: {data['EraseCount'].min()}")
        print(f"Standard deviation: {data['EraseCount'].std():.2f}")
        print()
        
        # Statistics per plane
        print("Statistics by Plane:")
        print("-" * 60)
        for plane_id in sorted(data['PlaneID'].unique()):
            plane_data = data[data['PlaneID'] == plane_id]
            print(f"Plane {plane_id:2d}: Avg={plane_data['EraseCount'].mean():6.2f}, "
                  f"Max={plane_data['EraseCount'].max():5d}, "
                  f"Min={plane_data['EraseCount'].min():5d}")
        print("=" * 60)
    except Exception as e:
        print(f"Error: {e}")

if __name__ == '__main__':
    # Print statistics
    print_statistics()
    
    if len(sys.argv) > 1:
        try:
            plane_id = int(sys.argv[1])
            print(f"\nVisualizing Plane {plane_id}...\n")
            visualize_erase_counts(plane_id=plane_id)
        except ValueError:
            print(f"Invalid plane ID: {sys.argv[1]}")
            sys.exit(1)
    else:
        print("\nVisualizing all planes...\n")
        visualize_erase_counts()
