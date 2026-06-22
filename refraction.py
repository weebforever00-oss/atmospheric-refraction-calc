#!/usr/bin/env python3
"""
Atmospheric Refraction Calculator
==================================
Models how Earth's atmosphere bends starlight, making celestial
objects appear higher than they truly are.

Key phenomenon: The Sun is visible ~2 minutes AFTER it has
geometrically set below the horizon due to refraction.
"""

import math


def atmospheric_refraction(apparent_altitude_deg):
    """Calculate atmospheric refraction correction.
    
    Uses Bennett's formula (accurate for altitudes > 5°):
    R = 1 / tan(h + 7.31/(h + 4.4)) arcminutes
    
    Near horizon (< 5°), applies Saemundsson correction.
    
    Args:
        apparent_altitude_deg: Observed altitude in degrees
        
    Returns:
        Refraction in arcminutes (positive = object appears higher)
    """
    h = max(apparent_altitude_deg, 0.01)  # avoid division by zero
    
    if h >= 15:
        # Simplified formula for high altitudes
        R = 1.02 / math.tan(math.radians(h + 10.3 / (h + 5.11)))
    elif h >= 5:
        # Bennett's formula
        R = 1 / math.tan(math.radians(h + 7.31 / (h + 4.4)))
    else:
        # Near-horizon: Saemundsson + interpolation
        R = 1.02 / math.tan(math.radians(h + 10.3 / (h + 5.11)))
        # Additional correction for very low altitudes
        if h < 2:
            R *= (1 + 0.0013 * (2 - h))
    
    return R  # arcminutes


def true_to_apparent(true_alt_deg):
    """Convert true altitude to apparent (observed) altitude."""
    refraction = atmospheric_refraction(true_alt_deg) / 60  # convert to degrees
    return true_alt_deg + refraction


def apparent_to_true(apparent_alt_deg):
    """Convert apparent (observed) altitude to true altitude."""
    # Iterative correction (refraction depends on apparent altitude)
    true_alt = apparent_alt_deg
    for _ in range(3):
        refraction = atmospheric_refraction(true_alt) / 60
        true_alt = apparent_alt_deg - refraction
    return true_alt


def sunrise_sunset_refraction():
    """Calculate the refraction effect on sunrise/sunset timing."""
    # At sunrise/sunset, Sun's center is at 0° true altitude
    # But upper limb is at -0.25° (Sun's radius ~16 arcmin)
    # Standard refraction at horizon: ~34 arcmin
    
    sun_radius_arcmin = 16  # Sun's apparent radius
    refraction_horizon = atmospheric_refraction(0)  # arcminutes
    
    # Apparent altitude of Sun's upper limb at geometric horizon
    # True center at 0°, upper limb at +16', refraction adds +34'
    apparent_upper_limb = 0 + sun_radius_arcmin/60 + refraction_horizon/60
    
    # Sun diameter for timing
    sun_diameter_deg = 2 * sun_radius_arcmin / 60
    
    # At equator, Sun moves ~1° per 4 minutes of time
    degrees_per_minute = 1 / 4
    
    extra_minutes = refraction_horizon / 60 / degrees_per_minute
    
    return {
        "refraction_arcmin": refraction_horizon,
        "extra_visibility_minutes": round(extra_minutes, 1),
        "sun_visible_when_geometrically_below": f"{refraction_horizon:.0f} arcmin",
    }


def main():
    print("=" * 60)
    print("ATMOSPHERIC REFRACTION CALCULATOR")
    print("=" * 60)
    
    # Refraction table
    print("\n📐 Refraction vs Apparent Altitude:")
    print("-" * 55)
    print(f"  {'Altitude':>10s}  {'Refraction':>12s}  {'True Alt':>10s}  {'Effect':>15s}")
    print(f"  {'(degrees)':>10s}  {'(arcmin)':>12s}  {'(degrees)':>10s}")
    print("-" * 55)
    
    for apparent_alt in [0.1, 0.5, 1, 2, 5, 10, 15, 30, 45, 60, 90]:
        ref = atmospheric_refraction(apparent_alt)
        true_alt = apparent_to_true(apparent_alt)
        if apparent_alt < 1:
            effect = "CRITICAL"
        elif apparent_alt < 5:
            effect = "significant"
        elif apparent_alt < 15:
            effect = "moderate"
        else:
            effect = "small"
        print(f"  {apparent_alt:10.1f}  {ref:12.2f}  {true_alt:10.3f}  {effect:>15s}")
    
    # Sunrise/sunset
    print("\n🌅 Sunrise/Sunset Refraction Effect:")
    print("-" * 45)
    result = sunrise_sunset_refraction()
    print(f"  Refraction at horizon      : {result['refraction_arcmin']:.1f} arcmin")
    print(f"  Sun visible extra           : {result['extra_visibility_minutes']:.1f} minutes")
    print(f"  Sun seen when below horizon : {result['sun_visible_when_geometrically_below']}")
    
    print("\n🔑 Key Insight:")
    print("  The Sun is ~34 arcmin ABOVE where it appears to be.")
    print("  At sunset, the Sun is already FULLY below the geometric")
    print("  horizon when you see it 'touch' the water.")
    print("  This gives us ~2 extra minutes of daylight every sunset!")
    
    # Refraction varies with wavelength (atmospheric dispersion)
    print("\n🌈 Atmospheric Dispersion (wavelength dependence):")
    print("  Blue light refracts MORE than red light.")
    print("  At 0° altitude: ~1 arcmin difference between red/blue.")
    print("  → This is why the Sun appears flattened at sunset")
    print("  → Bottom edge (blue) refracted up more than top (red)")


if __name__ == "__main__":
    main()
