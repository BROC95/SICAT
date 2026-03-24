"""
NCI RDG Scatter Plot - equivalente Python del script gnuplot de Multiwfn
Grafica RDG vs sign(lambda2)*rho con colormap NCI estándar

Uso:
    python rdg_scatter.py                  # usa 'output.txt' por defecto
    python rdg_scatter.py mi_archivo.txt   # especifica archivo
"""

import numpy as np
import matplotlib.pyplot as plt
import matplotlib.colors as mcolors
import sys
import os


def load_data(filepath="output.txt"):
    """Carga el archivo de salida de Multiwfn (columnas: x y z sign_l2_rho RDG ...)"""
    if not os.path.exists(filepath):
        raise FileNotFoundError(f"No se encontró el archivo: {filepath}")
    data = np.loadtxt(filepath, comments="#")
    # Columna 4 (índice 3): sign(lambda2)*rho  |  Columna 5 (índice 4): RDG
    sign_l2_rho = data[:, 3]
    rdg = data[:, 4]
    return sign_l2_rho, rdg


def make_nci_colormap():
    """
    Crea el colormap NCI estándar:
      azul  en -0.035  (interacciones atractivas fuertes, ej. enlaces H)
      verde en -0.0075 (interacciones débiles de van der Waals)
      rojo  en  0.020  (repulsión / tensión de anillo)
    """
    cmap_points = [
        (-0.035, (0.0,  0.0,  1.0)),   # azul
        (-0.0075,(0.0,  0.7,  0.0)),   # verde
        ( 0.020, (1.0,  0.0,  0.0)),   # rojo
    ]
    vmin, vmax = cmap_points[0][0], cmap_points[-1][0]
    norm_positions = [(v - vmin) / (vmax - vmin) for v, _ in cmap_points]
    colors = [c for _, c in cmap_points]
    cmap = mcolors.LinearSegmentedColormap.from_list(
        "NCI", list(zip(norm_positions, colors))
    )
    return cmap, vmin, vmax


def plot_rdg_scatter(filepath="output.txt", save_pdf=True, save_png=True):
    sign_l2_rho, rdg = load_data(filepath)

    cmap, vmin, vmax = make_nci_colormap()
    norm = mcolors.Normalize(vmin=vmin, vmax=vmax)

    fig, ax = plt.subplots(figsize=(8, 6))

    sc = ax.scatter(
        sign_l2_rho, rdg,
        c=sign_l2_rho,
        cmap=cmap,
        norm=norm,
        s=1.5,          # equivalente a pointsize 0.3 en gnuplot
        linewidths=0,
        rasterized=True
    )

    # --- Colorbar ---
    cb = fig.colorbar(sc, ax=ax, pad=0.02)
    cb_ticks = np.arange(-0.035, 0.021, 0.005)
    cb.set_ticks(cb_ticks)
    cb.set_ticklabels([f"{t:.3f}" for t in cb_ticks])
    cb.ax.tick_params(labelsize=11)

    # --- Ejes ---
    ax.set_xlim(-0.05, 0.05)
    ax.set_ylim(0.0, 2.0)

    x_ticks = np.arange(-0.05, 0.051, 0.01)
    y_ticks = np.arange(0.0, 2.01, 0.2)
    ax.set_xticks(x_ticks)
    ax.set_yticks(y_ticks)
    ax.xaxis.set_major_formatter(plt.FormatStrFormatter("%.2f"))
    ax.yaxis.set_major_formatter(plt.FormatStrFormatter("%.1f"))

    ax.tick_params(axis="both", which="both", direction="in",
                   top=False, right=False, labelsize=12)

    # --- Etiquetas ---
    ax.set_xlabel(r"sign($\lambda_2$)$\rho$ (a.u.)", fontsize=14)
    ax.set_ylabel("RDG", fontsize=14)

    # --- Borde ---
    for spine in ax.spines.values():
        spine.set_linewidth(1.8)

    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)

    plt.tight_layout()

    # --- Guardado ---
    base = os.path.splitext(filepath)[0]
    if save_pdf:
        out_pdf = f"{base}_RDGscatter.pdf"
        fig.savefig(out_pdf, dpi=300, bbox_inches="tight")
        print(f"Guardado: {out_pdf}")
    if save_png:
        out_png = f"{base}_RDGscatter.png"
        fig.savefig(out_png, dpi=300, bbox_inches="tight")
        print(f"Guardado: {out_png}")

    # plt.show()
    return fig, ax


if __name__ == "__main__":
    filepath = sys.argv[1] if len(sys.argv) > 1 else "output.txt"
    plot_rdg_scatter(filepath)