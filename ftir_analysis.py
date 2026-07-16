"""
FTIR spectral analysis helpers.

Read a spectrum CSV, smooth it, detect peaks, assign labels, and export results.
"""

from __future__ import annotations

from pathlib import Path
from typing import Optional, Tuple

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy.signal import find_peaks, savgol_filter

from ir_bands import assign_label


def load_spectrum(
    csv_path,
    wavenumber_col: str = "wavenumber_cm-1",
    absorbance_col: str = "absorbance",
) -> Tuple[np.ndarray, np.ndarray]:
    """Load FTIR CSV and return sorted arrays (high → low wavenumber)."""
    csv_path = Path(csv_path)
    if not csv_path.exists():
        raise FileNotFoundError(f"Spectrum file not found: {csv_path}")

    data = pd.read_csv(csv_path)
    if wavenumber_col not in data.columns or absorbance_col not in data.columns:
        raise ValueError(
            f"CSV must have columns '{wavenumber_col}' and '{absorbance_col}'. "
            f"Found: {list(data.columns)}"
        )

    wn = data[wavenumber_col].to_numpy(dtype=float)
    ab = data[absorbance_col].to_numpy(dtype=float)

    order = np.argsort(wn)[::-1]
    return wn[order], ab[order]


def smooth_spectrum(
    absorbance: np.ndarray,
    window: int = 15,
    polyorder: int = 3,
) -> np.ndarray:
    """Apply Savitzky–Golay smoothing. Window length must be odd."""
    if window % 2 == 0:
        window += 1
    if window < polyorder + 2:
        window = polyorder + 2
        if window % 2 == 0:
            window += 1
    return savgol_filter(absorbance, window_length=window, polyorder=polyorder)


def detect_peaks(
    wavenumber: np.ndarray,
    absorbance: np.ndarray,
    height: float = 0.15,
    prominence: float = 0.08,
    distance: int = 20,
) -> pd.DataFrame:
    """Detect peaks and return a table with labels."""
    peak_idx, _ = find_peaks(
        absorbance,
        height=height,
        prominence=prominence,
        distance=distance,
    )

    peak_wn = wavenumber[peak_idx]
    peak_ab = absorbance[peak_idx]
    labels = [assign_label(float(x)) for x in peak_wn]

    return pd.DataFrame(
        {
            "peak_number": np.arange(1, len(peak_wn) + 1),
            "wavenumber_cm-1": np.round(peak_wn, 2),
            "absorbance": np.round(peak_ab, 6),
            "label": labels,
        }
    )


def plot_spectrum_with_peaks(
    wavenumber: np.ndarray,
    absorbance: np.ndarray,
    peaks: pd.DataFrame,
    title: str = "FTIR Spectrum",
    save_path: Optional[Path] = None,
    show: bool = True,
):
    """Plot spectrum, mark peaks, optionally save PNG."""
    fig, ax = plt.subplots(figsize=(11, 5))
    ax.plot(wavenumber, absorbance, color="steelblue", linewidth=1.2, label="Spectrum")

    if len(peaks) > 0:
        ax.plot(
            peaks["wavenumber_cm-1"],
            peaks["absorbance"],
            "ro",
            markersize=6,
            label="Peaks",
        )
        for _, row in peaks.iterrows():
            short = str(row["label"]).split("(")[0].strip()
            ax.annotate(
                f"{row['wavenumber_cm-1']:.0f}\n{short}",
                xy=(row["wavenumber_cm-1"], row["absorbance"]),
                xytext=(0, 12),
                textcoords="offset points",
                ha="center",
                fontsize=7,
                color="darkred",
            )

    ax.set_xlabel("Wavenumber (cm^-1)")
    ax.set_ylabel("Absorbance")
    ax.set_title(title)
    ax.invert_xaxis()
    ax.grid(True, alpha=0.3)
    ax.legend(loc="upper right")
    plt.tight_layout()

    if save_path is not None:
        save_path = Path(save_path)
        save_path.parent.mkdir(parents=True, exist_ok=True)
        fig.savefig(save_path, dpi=150)

    if show:
        plt.show()
    else:
        plt.close(fig)

    return fig


def analyze_ftir(
    csv_path,
    wavenumber_col: str = "wavenumber_cm-1",
    absorbance_col: str = "absorbance",
    height: float = 0.15,
    prominence: float = 0.08,
    distance: int = 20,
    window: int = 15,
    results_dir: str | Path = "results",
    save_prefix: str = "ftir",
    show_plot: bool = True,
) -> pd.DataFrame:
    """
    Full pipeline: load → smooth → detect peaks → label → save CSV/PNG.

    Returns
    -------
    peaks : pandas.DataFrame
    """
    results_dir = Path(results_dir)
    results_dir.mkdir(parents=True, exist_ok=True)

    wn, ab = load_spectrum(csv_path, wavenumber_col, absorbance_col)
    ab_smooth = smooth_spectrum(ab, window=window)
    peaks = detect_peaks(
        wn,
        ab_smooth,
        height=height,
        prominence=prominence,
        distance=distance,
    )

    csv_out = results_dir / f"{save_prefix}_peaks.csv"
    fig_out = results_dir / f"{save_prefix}_labeled_spectrum.png"
    peaks.to_csv(csv_out, index=False)

    plot_spectrum_with_peaks(
        wn,
        ab_smooth,
        peaks,
        title=f"FTIR Analysis - {Path(csv_path).name}",
        save_path=fig_out,
        show=show_plot,
    )

    print(f"Peaks found: {len(peaks)}")
    print(f"Saved: {csv_out}")
    print(f"Saved: {fig_out}")
    return peaks


if __name__ == "__main__":
    sample = Path(__file__).resolve().parent / "sample_data" / "sample_ftir.csv"
    table = analyze_ftir(sample, save_prefix="sample", show_plot=False)
    print(table.to_string(index=False))
