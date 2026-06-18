"""
IRI Scatter Plot - Equivalente Python del script gnuplot IRIscatter de Multiwfn

Grafica:
    IRI vs sign(lambda2)*rho

Uso:
    python iri_scatter.py
    python iri_scatter.py output.txt
"""

import numpy as np
import matplotlib.pyplot as plt
import matplotlib.colors as mcolors
import sys
import os


def load_data(filepath="output.txt"):
    """
    Carga el archivo de salida de Multiwfn.

    Columnas:
        4 -> sign(lambda2)*rho
        5 -> IRI
    """
    if not os.path.exists(filepath):
        raise FileNotFoundError(f"No se encontró el archivo: {filepath}")

    data = np.loadtxt(filepath, comments="#")

    sign_l2_rho = data[:, 3]
    iri = data[:, 4]

    return sign_l2_rho, iri


def make_iri_colormap():
    """
    Replica:

    set palette defined (
        -0.04 "blue",
         0.00 "green",
         0.02 "red"
    )
    """

    cmap_points = [
        (-0.04, (0.0, 0.0, 1.0)),  # azul
        ( 0.00, (0.0, 1.0, 0.0)),  # verde
        ( 0.02, (1.0, 0.0, 0.0)),  # rojo
    ]

    vmin = -0.04
    vmax = 0.02

    norm_positions = [
        (v - vmin) / (vmax - vmin)
        for v, _ in cmap_points
    ]

    colors = [c for _, c in cmap_points]

    cmap = mcolors.LinearSegmentedColormap.from_list(
        "IRI",
        list(zip(norm_positions, colors))
    )

    return cmap, vmin, vmax


def plot_iri_scatter(filepath="output.txt",
                     save_pdf=True,
                     save_png=True):

    sign_l2_rho, iri = load_data(filepath)

    cmap, vmin, vmax = make_iri_colormap()

    norm = mcolors.Normalize(
        vmin=vmin,
        vmax=vmax
    )

    fig, ax = plt.subplots()

    sc = ax.scatter(
        sign_l2_rho,
        iri,
        c=sign_l2_rho,
        cmap=cmap,
        norm=norm,
        s=1.5,             # equivalente pointsize 0.3
        linewidths=0,
        rasterized=True
    )

    # ==========================
    # Colorbar
    # ==========================

    cb = fig.colorbar(
        sc,
        ax=ax,
        pad=0.02
    )

    cb_ticks = np.arange(
        -0.04,
        0.021,
        0.01
    )

    cb.set_ticks(cb_ticks)
    cb.set_ticklabels(
        [f"{t:.2f}" for t in cb_ticks]
    )

    cb.ax.tick_params(
        labelsize=11
    )

    # ==========================
    # Ejes
    # ==========================

    ax.set_xlim(-0.05, 0.05)
    ax.set_ylim(0.0, 5.0)

    x_ticks = np.arange(
        -0.05,
        0.051,
        0.01
    )

    y_ticks = np.arange(
        0.0,
        5.1,
        0.5
    )

    ax.set_xticks(x_ticks)
    ax.set_yticks(y_ticks)

    ax.xaxis.set_major_formatter(
        plt.FormatStrFormatter("%.2f")
    )

    ax.yaxis.set_major_formatter(
        plt.FormatStrFormatter("%.1f")
    )

    ax.tick_params(
        axis="both",
        which="both",
        direction="in",
        top=False,
        right=False,
        labelsize=12
    )

    # ==========================
    # Etiquetas
    # ==========================

    ax.set_xlabel(
        r"sign($\lambda_2$)$\rho$ (a.u.)",
        fontsize=14
    )

    ax.set_ylabel(
        "IRI (a.u.)",
        fontsize=14
    )

    # ==========================
    # Bordes
    # ==========================

    for spine in ax.spines.values():
        spine.set_linewidth(2.0)

    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)

    plt.tight_layout()

    # ==========================
    # Guardado
    # ==========================

    base = os.path.splitext(filepath)[0]

    if save_pdf:
        out_pdf = f"{base}_IRIscatter.pdf"
        fig.savefig(
            out_pdf,
            dpi=300,
            bbox_inches="tight"
        )
        print(f"Guardado: {out_pdf}")

    if save_png:
        out_png = f"{base}_IRIscatter.png"
        fig.savefig(
            out_png,
            dpi=300,
            bbox_inches="tight"
        )
        print(f"Guardado: {out_png}")

    # plt.show()

    return fig, ax


if __name__ == "__main__":

    filepath = (
        sys.argv[1]
        if len(sys.argv) > 1
        else "output.txt"
    )

    plot_iri_scatter(filepath)