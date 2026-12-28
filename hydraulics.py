import math

def manning_trapezoidal(bottom_width: float, depth: float, side_slope: float, slope: float, n: float) -> dict:
    """
    Calculate flow velocity and discharge in a trapezoidal open channel using Manning's equation.
    
    Parameters:
    bottom_width (b): Channel bottom width in meters (m)
    depth (y): Water flow depth in meters (m)
    side_slope (z): Horizontal to vertical side slope ratio (zH : 1V)
    slope (S): Longitudinal channel bed slope (m/m)
    n: Manning's roughness coefficient
    """
    if any(val <= 0 for val in [bottom_width, depth, slope, n]) or side_slope < 0:
        raise ValueError("Dimensions and slope must be positive values.")

    area = (bottom_width + side_slope * depth) * depth
    wetted_perimeter = bottom_width + 2 * depth * math.sqrt(1 + side_slope**2)
    hydraulic_radius = area / wetted_perimeter
    velocity = (1 / n) * (hydraulic_radius ** (2 / 3)) * (slope ** 0.5)
    discharge = area * velocity

    return {
        "area_m2": round(area, 4),
        "wetted_perimeter_m": round(wetted_perimeter, 4),
        "hydraulic_radius_m": round(hydraulic_radius, 4),
        "velocity_m_s": round(velocity, 4),
        "discharge_m3_s": round(discharge, 4)
    }

if __name__ == "__main__":
    # Example: Concrete trapezoidal drainage channel (n = 0.015)
    result = manning_trapezoidal(bottom_width=1.5, depth=0.8, side_slope=1.0, slope=0.002, n=0.015)
    print("Open Channel Flow Results:", result)
