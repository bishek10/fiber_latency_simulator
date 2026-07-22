"""
Distance calculation between two points on Earth, using the
haversine formula (accounts for Earth's curvature - straight-line
"as the crow flies" distance, not driving/cable distance).
"""

import math

EARTH_RADIUS_KM = 6371

# A few preset cities so you don't have to look up lat/long every time.
# Feel free to add more.
CITIES = {
    "new_york": (40.7128, -74.0060),
    "london": (51.5074, -0.1278),
    "tokyo": (35.6762, 139.6503),
    "atlanta": (33.7490, -84.3880),
    "sydney": (-33.8688, 151.2093),
    "sao_paulo": (-23.5505, -46.6333),
}


def haversine_distance(lat1: float, lon1: float, lat2: float, lon2: float) -> float:
    """
    Calculate the great-circle distance (km) between two points
    given their latitude/longitude in decimal degrees.
    """
    # Convert degrees to radians - trig functions in Python expect radians
    lat1_rad = math.radians(lat1)
    lon1_rad = math.radians(lon1)
    lat2_rad = math.radians(lat2)
    lon2_rad = math.radians(lon2)

    dlat = lat2_rad - lat1_rad
    dlon = lon2_rad - lon1_rad

    # The haversine formula itself
    a = math.sin(dlat / 2) ** 2 + math.cos(lat1_rad) * math.cos(lat2_rad) * math.sin(dlon / 2) ** 2
    c = 2 * math.atan2(math.sqrt(a), math.sqrt(1 - a))

    return EARTH_RADIUS_KM * c


def distance_between_cities(city1: str, city2: str) -> float:
    """
    Look up two cities by name from the CITIES dict and return
    the distance between them in km.
    """
    lat1, lon1 = CITIES[city1]
    lat2, lon2 = CITIES[city2]
    return haversine_distance(lat1, lon1, lat2, lon2)


if __name__ == "__main__":
    # Sanity check - NYC to London should be roughly 5,570-5,600 km
    dist = distance_between_cities("new_york", "london")
    print(f"New York -> London: {dist:.1f} km")

    dist2 = distance_between_cities("atlanta", "tokyo")
    print(f"Atlanta -> Tokyo: {dist2:.1f} km")
