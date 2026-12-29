
import json
from ecu_simulator import AEBInput, VirtualAEBECU

ecu = VirtualAEBECU()

baseline = {
    "Normal Driving": "NORMAL",
    "Emergency Braking": "EMERGENCY_BRAKING",
    "Collision Warning": "COLLISION_WARNING",
    "Sensor Failure": "SENSOR_FAULT",
    "Brake System Failure": "BRAKE_FAULT"
}

scenarios = [
    ("Normal Driving", AEBInput(20, 200, 0, True, True)),
    ("Emergency Braking", AEBInput(20, 25, 0, True, True)),
    ("Collision Warning", AEBInput(20, 70, 0, True, True)),
    ("Sensor Failure", AEBInput(20, 25, 0, False, True)),
    ("Brake System Failure", AEBInput(20, 25, 0, True, False))
]

print("\n===== AUTOTRUST AI REGRESSION TESTING =====")

passed = 0
failed = 0

for name, data in scenarios:
    result = ecu.process(data)
    actual = result["status"]
    expected = baseline[name]

    if actual == expected:
        print(f"PASS: {name}")
        passed += 1
    else:
        print(f"REGRESSION DETECTED: {name}")
        print("Expected:", expected)
        print("Actual:", actual)
        failed += 1

print("\n===== REGRESSION SUMMARY =====")
print("Total Tests:", len(scenarios))
print("Passed:", passed)
print("Failed:", failed)

if failed == 0:
    print("Release Status: BASELINE MATCHED")
else:
    print("Release Status: REGRESSION DETECTED")
