import math

def _raw_fare(distance_km, waiting_minutes=0):
    fare = 25
    if distance_km > 1.5:
        fare += (distance_km - 1.5) * 13
    fare += waiting_minutes * 1
    return fare

def calculate_fare(distance_km, waiting_minutes=0):
    return math.ceil(_raw_fare(distance_km, waiting_minutes))

def night_fare(distance_km, start_hour):
    fare = _raw_fare(distance_km)
    if start_hour < 5 or start_hour >= 22:
        fare = fare * 1.25
    return math.ceil(fare)
