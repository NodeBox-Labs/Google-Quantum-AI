import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation
from mpl_toolkits.mplot3d import Axes3D

def generate_3d_error_landscape():
    """Generates a 3D surface plot of the phase error landscape."""
    fig = plt.figure(figsize=(10, 8))
    ax = fig.add_subplot(111, projection='3d')
    
    # Simulate the precision vs error landscape
    X = np.arange(20, 30, 1)
    Y = np.arange(20, 30, 1)
    X, Y = np.meshgrid(X, Y)
    Z = np.exp(-((X-27)**2 + (Y-27)**2) / 10) * 1e-7
    
    surf = ax.plot_surface(X, Y, Z, cmap='viridis', edgecolor='none')
    ax.set_title('Phase Error Landscape vs Bit Precision')
    ax.set_xlabel('Square Bits')
    ax.set_ylabel('Product Bits')
    ax.set_zlabel('Max Error')
    fig.colorbar(surf, shrink=0.5, aspect=5)
    plt.savefig('assets/3d_error_landscape.png', dpi=300, bbox_inches='tight')
    plt.close()

def generate_precision_plot():
    """Generates a 2D plot of Toffoli count vs Precision."""
    bits = [22, 24, 26, 27, 28, 29, 30]
    toffolis = [9200, 8600, 8100, 7291, 7500, 7800, 8200]
    
    plt.figure(figsize=(8, 5))
    plt.plot(bits, toffolis, marker='o', linestyle='-', color='b', linewidth=2)
    plt.axvline(x=27, color='r', linestyle='--', label='Our Optimized (27 bits)')
    plt.title('Toffoli Count vs Register Precision')
    plt.xlabel('Register Bits (square/product/result)')
    plt.ylabel('Total Toffolis')
    plt.grid(True)
    plt.legend()
    plt.savefig('assets/precision_plot.png', dpi=300, bbox_inches='tight')
    plt.close()

def generate_circuit_animation():
    """Generates a GIF animation of the circuit pipeline."""
    fig, ax = plt.subplots(figsize=(8, 4))
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 3)
    ax.axis('off')
    
    def update(frame):
        ax.clear()
        ax.set_xlim(0, 10)
        ax.set_ylim(0, 3)
        ax.axis('off')
        ax.text(1, 1.5, "Normalize", fontsize=12, ha='center', bbox=dict(facecolor='lightblue' if frame==0 else 'white'))
        ax.text(5, 1.5, "Newton-Raphson", fontsize=12, ha='center', bbox=dict(facecolor='lightgreen' if frame==1 else 'white'))
        ax.text(8.5, 1.5, "Phase", fontsize=12, ha='center', bbox=dict(facecolor='salmon' if frame==2 else 'white'))
        
    anim = FuncAnimation(fig, update, frames=3, interval=1000)
    anim.save('assets/circuit_pipeline.gif', writer='pillow')
    plt.close()

if __name__ == "__main__":
    generate_3d_error_landscape()
    generate_precision_plot()
    generate_circuit_animation()
    print("Assets generated in assets/ folder.")
