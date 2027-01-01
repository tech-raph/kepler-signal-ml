import matplotlib.pyplot as plt
import numpy as np

from kepler_ml.config import DatasetPaths
from kepler_ml.preprocess import load_kepler_data


def plot_light_curves(labels: np.ndarray, flux: np.ndarray, n_per_class: int = 3) -> None:
    """Plot the first few raw light curves of each class (planet vs. non-planet)."""
    planet_idx = np.flatnonzero(labels == 1)[:n_per_class]
    non_planet_idx = np.flatnonzero(labels == 0)[:n_per_class]

    fig, axes = plt.subplots(n_per_class, 2, figsize=(14, 2.5 * n_per_class), squeeze=False)
    columns = [
        (planet_idx, "Planet (label 1)", "tab:orange"),
        (non_planet_idx, "Non-planet (label 0)", "tab:blue"),
    ]
    for col, (indices, title, color) in enumerate(columns):
        axes[0, col].set_title(title)
        for row in range(n_per_class):
            ax = axes[row, col]
            if row >= len(indices):
                ax.axis("off")
                continue
            star = int(indices[row])
            ax.plot(flux[star], color=color, linewidth=0.6)
            ax.set_ylabel(f"star {star}\nflux")
        axes[-1, col].set_xlabel("time step")

    fig.suptitle("Raw Kepler light curves")
    fig.tight_layout()
    plt.show()


def main() -> None:
    paths = DatasetPaths()
    labels, flux = load_kepler_data(paths.test_csv)
    print(labels.shape)
    print(flux.shape)
    plot_light_curves(labels, flux)


if __name__ == "__main__":
    main()
