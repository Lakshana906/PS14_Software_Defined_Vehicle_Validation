import json

scenarios = [
    {
        "name": "Normal Driving",
        "vehicle_speed": 20,
        "obstacle_distance": 200,
        "obstacle_speed": 0,
        "sensor_valid": True,
        "brake_system_ok": True
    },
    {
        "name": "Emergency Braking",
        "vehicle_speed": 20,
        "obstacle_distance": 25,
        "obstacle_speed": 0,
        "sensor_valid": True,
        "brake_system_ok": True
    },
    {
        "name": "Collision Warning",
        "vehicle_speed": 20,
        "obstacle_distance": 70,
        "obstacle_speed": 0,
        "sensor_valid": True,
        "brake_system_ok": True
    },
    {
        "name": "Sensor Failure",
        "vehicle_speed": 20,
        "obstacle_distance": 25,
        "obstacle_speed": 0,
        "sensor_valid": False,
        "brake_system_ok": True
    },
    {
        "name": "Brake System Failure",
        "vehicle_speed": 20,
        "obstacle_distance": 25,
        "obstacle_speed": 0,
        "sensor_valid": True,
        "brake_system_ok": False
    }
]

with open("test_scenarios.json", "w") as file:
    json.dump(scenarios, file, indent=4)

print("AEB test scenarios generated successfully!")

for scenario in scenarios:
    print(scenario["name"])