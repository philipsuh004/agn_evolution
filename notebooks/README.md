# Analysis Notebooks

Jupyter notebooks for analyzing blazar luminosity evolution.

## 01_gamma_ray_luminosity_analysis.ipynb

Main analysis pipeline for gamma-ray luminosity evolution of FSRQs. Loads Fermi LAT catalog and VLBI data, converts flux to luminosity using cosmological distances, applies K-corrections for redshift effects, uses Kendall's tau to optimize evolution parameters, calculates cumulative and differential luminosity functions, and fits broken power-law models. The optimal evolution exponent is approximately 5.67.

## 02_radio_luminosity_analysis.ipynb

Radio luminosity analysis following the same methods as the gamma-ray analysis but applied to 2.3 GHz observations. K-corrections use a radio spectral index of 0.4. The optimal evolution exponent for radio data is approximately 5.88.

## 03_flux_limit_analysis.ipynb

Explores observational flux limits and their effects on sample completeness.

## 04_ppc_analysis.ipynb

Supplementary analysis methods applied to the blazar sample.

## 05_radio_temperature_analysis.ipynb

Analysis of radio brightness temperatures for sources in the sample.

## Usage

Begin with notebook 01 or 02 for the main analysis. Run cells sequentially from top to bottom. Key plots and results appear in the final cells. All notebooks expect data files in the ../data/ directory.

Dependencies are listed in requirements.txt in the project root.
