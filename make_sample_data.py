"""Generate a synthetic FTIR-like spectrum for demos and testing."""

from pathlib import Path

import numpy as np
import pandas as pd

OUT = Path(__file__).resolve().parent / "sample_data" / "sample_ftir.csv"

# Common organic IR peak positions (cm^-1) used only for demo peaks
DEMO_PEAKS = [
    (3300, 0.55, 80),   # O-H stretch (broad-ish)
    (2920, 0.45, 25),   # C-H stretch
    (2850, 0.30, 20),   # C-H stretch
    (1710, 0.90, 18),   # C=O stretch
    (1450, 0.35, 22),   # C-H bend
    (1250, 0.40, 20),   # C-O stretch
    (1050, 0.50, 25),   # C-O stretch
]


def gaussian(x, center, height, width):
    return height * np.exp(-0.5 * ((x - center) / width) ** 2)


def main():
    # Typical mid-IR range; FTIR is often plotted high -> low wavenumber
    wavenumber = np.linspace(4000, 400, 1801)
    absorbance = 0.05 + 0.01 * np.random.default_rng(42).normal(size=wavenumber.size)

    for center, height, width in DEMO_PEAKS:
        absorbance += gaussian(wavenumber, center, height, width)

    absorbance = np.clip(absorbance, 0, None)

    df = pd.DataFrame(
        {
            "wavenumber_cm-1": np.round(wavenumber, 2),
            "absorbance": np.round(absorbance, 6),
        }
    )
    OUT.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(OUT, index=False)
    print(f"Wrote {OUT} ({len(df)} points)")


if __name__ == "__main__":
    main()
