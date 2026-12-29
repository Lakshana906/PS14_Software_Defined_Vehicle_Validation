
import json
from ecu_simulator import AEBInput, VirtualAEBECU

ecu = VirtualAEBECU()

with open("test_scenarios.json", "r") as file:
    scenarios = json.load(file)

expected_results = {
    "Normal Driving": "NORMAL",
    "Emergency Braking": "EMERGENCY_BRAKING",
    "Collision Warning": "COLLISION_WARNING",
    "Sensor Failure": "SENSOR_FAULT",
    "Brake System Failure": "BRAKE_FAULT"
}

passed = 0
failed = 0

print("\n===== AUTOTRUST AI TEST ENGINE =====")

for scenario in scenarios:
    name = scenario["name"]

    data = AEBInput(
        vehicle_speed=scenario["vehicle_speed"],
        obstacle_distance=scenario["obstacle_distance"],
        obstacle_speed=scenario["obstacle_speed"],
        sensor_valid=scenario["sensor_valid"],
        brake_system_ok=scenario["brake_system_ok"]
    )

    result = ecu.process(data)

    expected = expected_results[name]
    actual = result["status"]

    if actual == expected:
        print(f"PASS: {name} | Expected: {expected} | Actual: {actual}")
        passed += 1
    else:
        print(f"FAIL: {name} | Expected: {expected} | Actual: {actual}")
        failed += 1

print("\n===== TEST SUMMARY =====")
print("Total Tests:", len(scenarios))
print("Passed:", passed)
print("Failed:", failed)

if failed == 0:
    print("Overall Result: ALL TESTS PASSED")
else:
    print("Overall Result: SOME TESTS FAILED")
