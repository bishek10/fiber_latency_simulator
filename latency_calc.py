"""
Core latency physics for the fiber optic simulator.

Models light travel time through solid-core (glass) vs hollow-core (air)
fiber, comparing theoretical (straight-line) vs realistic (route overhead)
latency.
"""

SPEED_OF_LIGHT_VACUUM = 299_792  # km/s

REFRACTIVE_INDEX = {
    "solid_core": 1.46,   # standard glass fiber
    "hollow_core": 1.0003  # air-core fiber (basically vacuum)
}

# Real fiber routes aren't straight lines - they follow cable paths,
# ocean floors, existing infrastructure. This is a rough industry-typical
# overhead factor.
ROUTE_OVERHEAD = 1.15

# Every ~50-100km, signal needs amplification/regeneration.
# Each amplifier (EDFA) adds only ~0.15 microseconds, from the few tens of
# metres of fiber inside it. Same value used for both mediums.
AMPLIFIER_SPACING_KM = 80
AMPLIFIER_DELAY_MS = {
    "solid_core": 0.00015,
    "hollow_core": 0.00015
}


def speed_in_medium(medium: str) -> float:
    """Speed of light (km/s) inside the given fiber medium."""
    return SPEED_OF_LIGHT_VACUUM / REFRACTIVE_INDEX[medium]


def calc_latency(distance_km: float, medium: str) -> dict:
    """
    Calculate theoretical and realistic one-way latency for a given
    distance and fiber medium.

    Returns a dict with:
      - theoretical_ms: pure straight-line, speed-of-light-in-medium latency
      - realistic_ms: theoretical + route overhead + amplifier delay
      - speed_km_s: propagation speed in this medium
    """
    speed = speed_in_medium(medium)

    theoretical_ms = (distance_km / speed) * 1000

    real_distance_km = distance_km * ROUTE_OVERHEAD
    propagation_ms = (real_distance_km / speed) * 1000

    num_amplifiers = real_distance_km / AMPLIFIER_SPACING_KM
    amplifier_overhead_ms = num_amplifiers * AMPLIFIER_DELAY_MS[medium]

    realistic_ms = propagation_ms + amplifier_overhead_ms

    return {
        "medium": medium,
        "distance_km": distance_km,
        "speed_km_s": speed,
        "theoretical_ms": round(theoretical_ms, 3),
        "realistic_ms": round(realistic_ms, 3),
    }


def compare_mediums(distance_km: float) -> dict:
    """Run both mediums for the same distance and compute the improvement."""
    solid = calc_latency(distance_km, "solid_core")
    hollow = calc_latency(distance_km, "hollow_core")

    improvement_pct = (
        (solid["realistic_ms"] - hollow["realistic_ms"]) / solid["realistic_ms"]
    ) * 100

    return {
        "solid_core": solid,
        "hollow_core": hollow,
        "improvement_pct": round(improvement_pct, 2),
    }


if __name__ == "__main__":
    # Quick sanity check - NYC to London (~5,600 km)
    result = compare_mediums(5600)
    print(f"Distance: {result['solid_core']['distance_km']} km (NYC-London)\n")
    print(f"Solid-core (glass):")
    print(f"  Theoretical: {result['solid_core']['theoretical_ms']} ms")
    print(f"  Realistic:   {result['solid_core']['realistic_ms']} ms\n")
    print(f"Hollow-core (air):")
    print(f"  Theoretical: {result['hollow_core']['theoretical_ms']} ms")
    print(f"  Realistic:   {result['hollow_core']['realistic_ms']} ms\n")
    print(f"Improvement: {result['improvement_pct']}% faster with hollow-core")
