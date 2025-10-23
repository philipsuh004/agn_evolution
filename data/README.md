# Data Files

This directory contains astronomical data used in the analysis.

## fermiVLBI.txt

Combined Fermi gamma-ray and VLBI radio observations. Text file with pipe-delimited fields containing 3,169 sources. Each entry includes B-name and J-name identifiers, radio flux at 2.3 GHz in Janskys (value of -1 indicates non-detection), Fermi source name from the 4FGL catalog, and gamma-ray flux at 1000 MeV.

## table-4LAC-DR2-h-Copy1.fits

Fermi LAT 4th Catalog of AGN, Data Release 2 (4LAC-DR2). FITS format file containing source names and positions, gamma-ray energy fluxes, power-law spectral indices, spectroscopic redshifts, AGN classifications (fsrq, bllac, etc.), and VLBI counterpart associations.

## vlbi_assoc-Copy1.dat.rtf

VLBI association data in RTF format containing source associations and identifications for Very Long Baseline Interferometry observations.

## filtered_data.csv

Processed dataset created by the analysis notebooks. CSV format with cleaned and merged data from fermiVLBI.txt.

## Data Sources

Fermi LAT: NASA's Fermi Gamma-ray Space Telescope Large Area Telescope

VLBI: Very Long Baseline Interferometry radio observations

4LAC-DR2: Fourth Fermi-LAT catalog of AGN, Data Release 2

## Sample Selection

The Fermi 4LAC catalog contains approximately 3,100 AGN sources. Filtering for FSRQs with measured redshifts reduces the sample to 668 sources. Merging with VLBI radio data yields 519 sources with detections in both gamma-ray and radio wavelengths. Applied flux limits are 3×10⁻¹² erg/cm²/s for gamma-ray and 4×10⁻¹⁵ erg/cm²/s for radio observations.
