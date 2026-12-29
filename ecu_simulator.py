
"""
PS 14 - AutoTrust AI
Virtual ECU for Automatic Emergency Braking (AEB)
"""

from dataclasses import dataclass, asdict


@dataclass
class AEBInput:
    vehicle_speed: float
    obstacle_distance: float
    obstacle_speed: float = 0.0
    sensor_valid: bool = True
    brake_system_ok: bool = True


class VirtualAEBECU:

    def __init__(self, ttc_threshold=2.5):
        self.ttc_threshold = ttc_threshold

    def process(self, data: AEBInput):

        # Validate input values
        if data.vehicle_speed < 0 or data.obstacle_speed < 0:
            return {
                "status": "INVALID_INPUT",
                "warning": "Invalid speed value",
                "brake_command": False,
                "ttc": None
            }

        if data.obstacle_distance < 0:
            return {
                "status": "INVALID_INPUT",
                "warning": "Invalid obstacle distance",
                "brake_command": False,
                "ttc": None
            }

        # Check sensor health
        if not data.sensor_valid:
            return {
                "status": "SENSOR_FAULT",
                "warning": "Sensor failure - driver intervention required",
                "brake_command": False,
                "ttc": None
            }

        # Check braking system health
        if not data.brake_system_ok:
            return {
                "status": "BRAKE_FAULT",
                "warning": "Brake system failure",
                "brake_command": False,
                "ttc": None
            }

        # Calculate relative closing speed
        closing_speed = data.vehicle_speed - data.obstacle_speed

        # Calculate Time to Collision
        if closing_speed > 0:
            ttc = data.obstacle_distance / closing_speed
        else:
            ttc = float("inf")

        # AEB decision
        if data.obstacle_distance == 0 or ttc <= self.ttc_threshold:
            status = "EMERGENCY_BRAKING"
            warning = "Collision risk detected - braking requested"
            brake = True

        elif ttc <= self.ttc_threshold * 2:
            status = "COLLISION_WARNING"
            warning = "Potential collision - reduce speed"
            brake = False

        else:
            status = "NORMAL"
            warning = "No immediate collision risk"
            brake = False

        return {
            "status": status,
            "warning": warning,
            "brake_command": brake,
            "ttc": round(ttc, 2) if ttc != float("inf") else None,
            "closing_speed": round(closing_speed, 2)
        }


if __name__ == "__main__":

    ecu = VirtualAEBECU()

    # Example simulated driving scenario
    scenario = AEBInput(
        vehicle_speed=20.0,
        obstacle_distance=25.0,
        obstacle_speed=0.0
    )

    result = ecu.process(scenario)

    print("\n===== AUTOTRUST AI - VIRTUAL AEB ECU =====")

    print("Input:")
    print(asdict(scenario))

    print("\nECU Output:")
    for key, value in result.items():
        print(f"{key}: {value}")
