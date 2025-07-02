import matplotlib.pyplot as plt
import matplotlib.animation as animation
import matplotlib.colors as mcolors

def animate_fire(frames):
    fig, ax = plt.subplots(figsize=(8, 8))

    # Define custom colormap
    cmap = mcolors.ListedColormap([
        '#f5deb3',  # 0: Unburned (light tan)
        '#ff4500',  # 1: Burning (red-orange)
        '#1c1c1c'   # 2: Burned (black)
    ])
    bounds = [0, 1, 2, 3]
    norm = mcolors.BoundaryNorm(bounds, cmap.N)

    img = ax.imshow(frames[0], cmap=cmap, norm=norm)
    ax.set_title("🔥 Fire Spread Simulation", fontsize=16, weight='bold')
    ax.axis('off')

    # Add color legend
    cbar = plt.colorbar(img, ax=ax, ticks=[0.5, 1.5, 2.5])
    cbar.ax.set_yticklabels(['Unburned', 'Burning', 'Burned'])
    cbar.set_label('Fire Status', rotation=270, labelpad=15)

    def update(i):
        img.set_data(frames[i])
        return [img]

    ani = animation.FuncAnimation(
        fig, update, frames=len(frames), interval=300, blit=True
    )

    plt.tight_layout()
    plt.show()
