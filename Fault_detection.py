import random
import time
from datetime import datetime

SAFE_LIMITS = {
    "temperature_c":   {"min": 20,  "max": 80},
    "pressure_bar":    {"min": 2.0, "max": 8.0},
    "vibration_mm_s":  {"min": 0.0, "max": 7.5},
    "flow_rate_lpm":   {"min": 30,  "max": 120},
    "current_amps":    {"min": 5.0, "max": 20.0},
}

WARNING_LIMITS = {
    "temperature_c":   {"min": 25,  "max": 70},
    "pressure_bar":    {"min": 2.5, "max": 7.5},
    "vibration_mm_s":  {"min": 0.0, "max": 6.0},
    "flow_rate_lpm":   {"min": 40,  "max": 110},
    "current_amps":    {"min": 6.0, "max": 18.0},
}

FAULT_TYPES = {
    "temperature_c":  "OVERHEATING / COOLING FAILURE",
    "pressure_bar":   "PRESSURE FAULT (LEAK OR BLOCKAGE)",
    "vibration_mm_s": "MECHANICAL FAULT (BEARING / IMBALANCE)",
    "flow_rate_lpm":  "FLOW FAULT (PUMP CAVITATION OR BLOCKAGE)",
    "current_amps":   "ELECTRICAL FAULT (MOTOR OVERLOAD)",
}

def simulate_sensors(scenario="random"):
    if scenario == "random":
        scenarios = ["normal", "overheat", "bearing", "pressure_low", "overload"]
        scenario = random.choice(scenarios)

    if scenario == "normal":
        return {
            "temperature_c":  round(random.uniform(40, 65), 1),
            "pressure_bar":   round(random.uniform(3.5, 6.5), 2),
            "vibration_mm_s": round(random.uniform(1.0, 5.0), 2),
            "flow_rate_lpm":  round(random.uniform(55, 100), 1),
            "current_amps":   round(random.uniform(8.0, 15.0), 1),
        }
    elif scenario == "overheat":
        return {
            "temperature_c":  round(random.uniform(85, 110), 1),
            "pressure_bar":   round(random.uniform(3.5, 6.5), 2),
            "vibration_mm_s": round(random.uniform(1.0, 5.0), 2),
            "flow_rate_lpm":  round(random.uniform(55, 100), 1),
            "current_amps":   round(random.uniform(8.0, 15.0), 1),
        }
    elif scenario == "bearing":
        return {
            "temperature_c":  round(random.uniform(40, 65), 1),
            "pressure_bar":   round(random.uniform(3.5, 6.5), 2),
            "vibration_mm_s": round(random.uniform(9.0, 15.0), 2),
            "flow_rate_lpm":  round(random.uniform(55, 100), 1),
            "current_amps":   round(random.uniform(8.0, 15.0), 1),
        }
    elif scenario == "pressure_low":
        return {
            "temperature_c":  round(random.uniform(40, 65), 1),
            "pressure_bar":   round(random.uniform(0.5, 1.8), 2),
            "vibration_mm_s": round(random.uniform(1.0, 5.0), 2),
            "flow_rate_lpm":  round(random.uniform(20, 35), 1),
            "current_amps":   round(random.uniform(8.0, 15.0), 1),
        }
    elif scenario == "overload":
        return {
            "temperature_c":  round(random.uniform(40, 65), 1),
            "pressure_bar":   round(random.uniform(3.5, 6.5), 2),
            "vibration_mm_s": round(random.uniform(1.0, 5.0), 2),
            "flow_rate_lpm":  round(random.uniform(55, 100), 1),
            "current_amps":   round(random.uniform(22.0, 28.0), 1),
        }

def check_sensor(sensor_name, value):
    safe    = SAFE_LIMITS[sensor_name]
    warning = WARNING_LIMITS[sensor_name]

    if value < safe["min"] or value > safe["max"]:
        direction = "HIGH" if value > safe["max"] else "LOW"
        return {"status": "FAULT", "message": f"Value {value} is {direction} — limit [{safe['min']}, {safe['max']}]"}
    if value < warning["min"] or value > warning["max"]:
        direction = "HIGH" if value > warning["max"] else "LOW"
        return {"status": "WARNING", "message": f"Value {value} is trending {direction} — watch closely"}
    return {"status": "OK", "message": f"Value {value} is within normal range [{safe['min']}, {safe['max']}]"} 

def analyse_readings(sensor_data):
    results = []
    for sensor_name, value in sensor_data.items():
        check = check_sensor(sensor_name, value)
        results.append({
            "sensor": sensor_name,
            "value": value,
            "status": check["status"],
            "message": check["message"],
            "fault_type": FAULT_TYPES.get(sensor_name) if check["status"]=="FAULT" else None
        })
    return results

def overall_status(results):
    statuses = [r["status"] for r in results]
    if "FAULT" in statuses: return "FAULT"
    if "WARNING" in statuses: return "WARNING"
    return "OK"

STATUS_ICONS = {"OK":"✅","WARNING":"⚠️ ","FAULT":"🔴"}
SENSOR_LABELS = {"temperature_c":"Temperature","pressure_bar":"Pressure","vibration_mm_s":"Vibration","flow_rate_lpm":"Flow Rate","current_amps":"Motor Current"}
SENSOR_UNITS = {"temperature_c":"°C","pressure_bar":"bar","vibration_mm_s":"mm/s","flow_rate_lpm":"L/min","current_amps":"A"}

def print_report(sensor_data, results, scenario="live"):
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    machine_status = overall_status(results)
    icon = STATUS_ICONS[machine_status]

    print(f"\n===== MACHINE FAULT REPORT ({timestamp}) =====")
    print(f"Scenario : {scenario.upper()}  |  Machine Status: {icon} {machine_status}")
    for r in results:
        name, val = r["sensor"], r["value"]
        print(f"{SENSOR_LABELS[name]:<15}: {val} {SENSOR_UNITS[name]} | {r['status']}")
    faults = [r for r in results if r["status"]=="FAULT"]
    if faults:
        print(">>> ACTIVE FAULTS:")
        for f in faults:
            print(f"  🔴 {f['fault_type']} — {f['message']}")
    print("="*50)

def run_continuous(cycles=10, scenario="random"):
    print(f"\nStarting live monitoring for {cycles} cycles...")
    for i in range(1, cycles+1):
        sensor_data = simulate_sensors(scenario)
        results = analyse_readings(sensor_data)
        status = overall_status(results)
        print_report(sensor_data, results, scenario)
        time.sleep(1)  # simulate real-time reading
    print("\nMonitoring complete.")

if __name__ == "__main__":
    run_continuous(cycles=15)