"""
Utility functions for blazar luminosity analysis.

This module provides reusable functions for data loading, 
cosmological calculations, and statistical analysis.
"""

import pandas as pd
import numpy as np
from astropy.cosmology import Planck18 as cosmo
from scipy.stats import kendalltau


def load_fermi_vlbi_data(filepath='data/fermiVLBI.txt'):
    """
    Load and parse the combined Fermi-VLBI dataset.
    
    Parameters
    ----------
    filepath : str
        Path to the fermiVLBI.txt file
        
    Returns
    -------
    pd.DataFrame
        Parsed dataframe with columns: Bname, Jname, Flux_2.3GHz_total, 
        Fermi_name, Flux_1000MeV
    """
    def parse_line(line):
        cleaned_line = line.replace('||', ' ').replace('|', ' ')
        components = cleaned_line.split()
        combined_component = f"{components[20]} {components[21]}"
        return [components[0], components[1], components[13], 
                combined_component, components[22]]
    
    parsed_data = []
    with open(filepath, 'r') as file:
        for line in file:
            if line.strip() and not line.startswith('#'):
                parsed_data.append(parse_line(line.strip()))
    
    df = pd.DataFrame(parsed_data, 
                     columns=["Bname", "Jname", "Flux_2.3GHz_total", 
                             "Fermi_name", "Flux_1000MeV"])
    df["Flux_2.3GHz_total"] = df["Flux_2.3GHz_total"].astype(float)
    df["Flux_1000MeV"] = df["Flux_1000MeV"].apply(
        lambda x: float(str(x).replace('D', 'e'))
    )
    
    return df


def flux_to_luminosity(flux, redshift):
    """
    Convert observed flux to intrinsic luminosity.
    
    Parameters
    ----------
    flux : float or array-like
        Observed flux in erg/cm²/s
    redshift : float or array-like
        Cosmological redshift
        
    Returns
    -------
    float or array-like
        Intrinsic luminosity in erg/s
    """
    luminosity_distance = cosmo.luminosity_distance(redshift).to('cm').value
    luminosity = 4 * np.pi * (luminosity_distance**2) * flux
    return luminosity


def apply_k_correction(luminosity, redshift, spectral_index):
    """
    Apply K-correction for redshift effects on observed flux.
    
    Parameters
    ----------
    luminosity : float or array-like
        Observed luminosity
    redshift : float or array-like
        Cosmological redshift
    spectral_index : float
        Spectral index (α for gamma-ray, typically 2.5; 
        or radio spectral index, typically 0.4)
        
    Returns
    -------
    float or array-like
        K-corrected luminosity
    """
    return luminosity * (1 + redshift) ** (spectral_index - 2)


def calculate_summary_stats(data):
    """
    Calculate summary statistics for the dataset.
    
    Parameters
    ----------
    data : pd.DataFrame
        Blazar dataset
        
    Returns
    -------
    dict
        Dictionary containing summary statistics
    """
    radio_detected = data[data["Flux_2.3GHz_total"] > 0]
    
    stats = {
        'total_sources': len(data),
        'radio_detected': len(radio_detected),
        'radio_detection_rate': len(radio_detected) / len(data),
        'gamma_flux_min': data['Flux_1000MeV'].min(),
        'gamma_flux_max': data['Flux_1000MeV'].max(),
        'gamma_flux_median': data['Flux_1000MeV'].median(),
        'radio_flux_min': radio_detected['Flux_2.3GHz_total'].min(),
        'radio_flux_max': radio_detected['Flux_2.3GHz_total'].max(),
        'radio_flux_median': radio_detected['Flux_2.3GHz_total'].median(),
    }
    
    return stats


def print_summary(stats):
    """
    Print formatted summary statistics.
    
    Parameters
    ----------
    stats : dict
        Summary statistics dictionary from calculate_summary_stats()
    """
    print("=" * 60)
    print("BLAZAR DATASET SUMMARY")
    print("=" * 60)
    print(f"\nTotal sources: {stats['total_sources']:,}")
    print(f"Radio detected: {stats['radio_detected']:,} "
          f"({stats['radio_detection_rate']:.1%})")
    print("\nGamma-ray Flux (at 1000 MeV):")
    print(f"  Range: {stats['gamma_flux_min']:.2e} to {stats['gamma_flux_max']:.2e}")
    print(f"  Median: {stats['gamma_flux_median']:.2e}")
    print("\nRadio Flux (at 2.3 GHz, detected sources only):")
    print(f"  Range: {stats['radio_flux_min']:.3f} to {stats['radio_flux_max']:.3f} Jy")
    print(f"  Median: {stats['radio_flux_median']:.3f} Jy")
    print("=" * 60)


if __name__ == "__main__":
    # Quick demo of the utilities
    print("Loading data...")
    data = load_fermi_vlbi_data()
    
    print("\nCalculating statistics...")
    stats = calculate_summary_stats(data)
    
    print_summary(stats)
    
    print("\nExample cosmological calculation:")
    print(f"  For z=1.0, luminosity distance = "
          f"{cosmo.luminosity_distance(1.0).to('Mpc'):.1f}")

