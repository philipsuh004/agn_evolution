# Blazar Luminosity Evolution Analysis

Statistical analysis and cosmological modeling of blazar luminosity evolution using multi-wavelength observations from Fermi (gamma-ray) and VLBI (radio) telescopes.

## Overview

Blazars are Active Galactic Nuclei (AGN) with relativistic jets oriented toward Earth. This analysis examines how blazar luminosities evolve with cosmic time (redshift) using approximately 500 Flat Spectrum Radio Quasars (FSRQs). The study combines gamma-ray and radio observations while accounting for observational biases and flux limits.

## Data Sources

The analysis uses three primary datasets:

Fermi LAT 4th AGN Catalog (4LAC-DR2) provides gamma-ray observations from the Fermi space telescope. VLBI radio observations at 2.3 GHz supply radio flux measurements. The combined dataset includes 519 FSRQs with detections in both wavelengths and measured redshifts.

## Analysis Notebooks

The notebooks directory contains the main analysis pipeline:

01_gamma_ray_luminosity_analysis.ipynb performs the complete gamma-ray analysis. It loads and merges Fermi and VLBI catalogs, converts flux to luminosity using cosmological distances, applies K-corrections for redshift effects, optimizes evolution parameters using Kendall's tau statistic, calculates cumulative luminosity functions, fits broken power-law models, and examines density evolution. The optimal evolution exponent is approximately 5.67.

02_radio_luminosity_analysis.ipynb applies the same methods to radio observations at 2.3 GHz. K-corrections use a radio spectral index of 0.4. The optimal evolution exponent for radio data is approximately 5.88.

Additional notebooks include flux limit analysis (03_flux_limit_analysis.ipynb), supplementary analyses (04_ppc_analysis.ipynb), and radio temperature studies (05_radio_temperature_analysis.ipynb).

## Installation

Install required dependencies:

```bash
pip install -r requirements.txt
```

## Usage

Two methods are available for exploring the data:

Using Python utilities directly:

```python
from utils import load_fermi_vlbi_data, calculate_summary_stats, print_summary

data = load_fermi_vlbi_data()
stats = calculate_summary_stats(data)
print_summary(stats)
```

Running Jupyter notebooks:

```bash
jupyter notebook
```

Navigate to the notebooks directory and open 01_gamma_ray_luminosity_analysis.ipynb or 02_radio_luminosity_analysis.ipynb. Run cells sequentially to reproduce the analysis.

## Results

Gamma-ray observations show strong luminosity evolution with exponent 5.67. Radio observations indicate evolution with exponent 5.88. Applied flux limits are 3×10⁻¹² erg/cm²/s for gamma-ray and 4×10⁻¹⁵ erg/cm²/s for radio. After applying Kendall's tau corrections, the flux-limited samples contain 163 gamma-ray sources and 200 radio sources.

The analysis produces cumulative and differential luminosity functions, density evolution plots, and broken power-law model fits.

## Methods

Data processing includes parsing and cleaning multi-format astronomical data (FITS and text files), cross-matching sources across catalogs, and handling non-detections.

Statistical analysis employs Kendall's tau statistic for censored data with flux limits, V_max bias correction for observational selection effects, and non-parametric rank-based tests.

Modeling uses scipy for broken power-law curve fitting, grid search for evolution parameter optimization, and astropy for cosmological distance-luminosity calculations.

Visualization includes log-scale scatter plots, histograms, cumulative and differential distributions, and multi-panel comparison figures using matplotlib.

## Potential Extensions

The codebase can be extended with machine learning classification for distinguishing FSRQ from BL Lac objects, clustering analysis for population studies, time-series analysis for variable sources, interactive dashboards using Plotly or Dash, and neural networks for photometric redshift estimation.

## Technical Details

The analysis assumes Planck18 cosmology with H₀=70 km/s/Mpc and Ωₘ=0.3. Luminosity evolution follows the form L(z) ∝ (1+z)^α × z_c^α / ((1+z)^α + z_c^α). Kendall's tau test determines optimal evolution parameters.
