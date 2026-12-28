def simply_supported_udl(length: float, load_udl: float) -> dict:
    """
    Calculate maximum reaction, shear force, and bending moment for a simply supported beam
    under a Uniformly Distributed Load (UDL).
    
    Parameters:
    length (L): Span length in meters (m)
    load_udl (w): Uniformly distributed load in kN/m
    """
    if length <= 0 or load_udl < 0:
        raise ValueError("Span length must be positive and load cannot be negative.")

    reaction = (load_udl * length) / 2
    max_shear = reaction
    max_moment = (load_udl * (length ** 2)) / 8

    return {
        "reaction_kN": round(reaction, 3),
        "max_shear_kN": round(max_shear, 3),
        "max_bending_moment_kNm": round(max_moment, 3)
    }

if __name__ == "__main__":
    # Example: 6m beam carrying 15 kN/m distributed load
    result = simply_supported_udl(length=6.0, load_udl=15.0)
    print("Beam Analysis Results:", result)
