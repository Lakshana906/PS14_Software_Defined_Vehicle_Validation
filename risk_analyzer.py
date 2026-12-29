
scenarios = [
    {"name": "Emergency Braking", "severity": 10, "probability": 9},
    {"name": "Brake System Failure", "severity": 10, "probability": 8},
    {"name": "Sensor Failure", "severity": 9, "probability": 8},
    {"name": "Collision Warning", "severity": 7, "probability": 6},
    {"name": "Normal Driving", "severity": 2, "probability": 2}
]

print("\n===== AUTOTRUST AI RISK ANALYSIS =====")

for scenario in scenarios:
    score = scenario["severity"] * scenario["probability"]
    scenario["risk_score"] = score

    if score >= 70:
        scenario["priority"] = "CRITICAL"
    elif score >= 40:
        scenario["priority"] = "HIGH"
    elif score >= 20:
        scenario["priority"] = "MEDIUM"
    else:
        scenario["priority"] = "LOW"

scenarios.sort(
    key=lambda x: x["risk_score"],
    reverse=True
)

for scenario in scenarios:
    print(
        f'{scenario["name"]} | '
        f'Risk Score: {scenario["risk_score"]} | '
        f'Priority: {scenario["priority"]}'
    )

print("\n===== TEST EXECUTION ORDER =====")

for index, scenario in enumerate(scenarios, start=1):
    print(f'{index}. {scenario["name"]}')
