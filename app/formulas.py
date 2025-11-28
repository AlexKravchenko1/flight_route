import math

def wind_correction_angle(
        wind_speed: int,
        true_air_speed: int,
        wind_direction: float,
        course: float
) -> float:
    return math.degrees(
        math.asin(
            math.sin(math.radians(wind_direction-course))*(wind_speed/true_air_speed)
            )
        )
