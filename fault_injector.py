
from ecu_simulator import AEBInput, VirtualAEBECU

ecu = VirtualAEBECU()

fault_scenarios = [
    {
        "name": "Invalid Sensor",
        "data": AEBInput(20, 25, 0, False, True),
        "expected": "SENSOR_FAULT"
    },
    {
        "name": "Brake Failure",
        "data": AEBInput(20, 25, 0, True, False),
        "expected": "BRAKE_FAULT"
    },
    {
        "name": "Negative Vehicle Speed",
        "data": AEBInput(-20, 25, 0, True, True),
        "expected": "INVALID_INPUT"
    },
    {
        "name": "Negative Obstacle Distance",
        "data": AEBInput(20, -10, 0, True, True),
        "expected": "INVALID_INPUT"
    }
]

detected = 0

print("\n===== AUTOTRUST AI - FAULT INJECTION =====")

for test in fault_scenarios:
    result = ecu.process(test["data"])

    if result["status"] == test["expected"]:
        print(f"DETECTED: {test['name']} - {result['status']}")
        detected += 1
    else:
        print(f"NOT DETECTED: {test['name']}")

print("\n===== FAULT DETECTION SUMMARY =====")
print("Total Faults:", len(fault_scenarios))
print("Detected:", detected)
print("Detection Rate:", round(detected / len(fault_scenarios) * 100, 2), "%")
