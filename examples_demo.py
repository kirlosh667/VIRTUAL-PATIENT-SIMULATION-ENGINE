import sys
import os
import json

# Add project root to path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from src.virtual_patient.virtual_patient import VirtualPatient

def demo():
    print("="*60)
    print("VIRTUAL PATIENT SIMULATION ENGINE DEMO")
    print("="*60)
    
    # 1. Load a patient (simulated output from OCR pipeline)
    patient_data = {
        "age": 55,
        "systolic_bp": 145,
        "diastolic_bp": 92,
        "cholesterol_level": 240.0,
        "glucose_level": 115.0,
        "BMI": 30.2
    }
    
    patient = VirtualPatient(patient_data)
    print(f"\nBaseline Patient Vitals: SBP: {patient_data['systolic_bp']}, Glucose: {patient_data['glucose_level']}")
    
    # 2. Scenario A: Healthy Lifestyle
    scenario_a = {
        "exercise_minutes_per_day": 45,
        "diet_type": "balanced",
        "smoking_status": False,
        "alcohol_units_per_week": 0,
        "sleep_hours_per_night": 8,
        "stress_level": "low"
    }
    
    print("\nSimulating Scenario A: Healthy Lifestyle (6 months)...")
    pred_a = patient.simulate(lifestyle=scenario_a, months=6)
    print(json.dumps(pred_a, indent=4))
    
    # 3. Scenario B: Unhealthy Lifestyle
    scenario_b = {
        "exercise_minutes_per_day": 0,
        "diet_type": "high_fat",
        "smoking_status": True,
        "alcohol_units_per_week": 15,
        "sleep_hours_per_night": 5,
        "stress_level": "high"
    }
    
    print("\nSimulating Scenario B: Unhealthy Lifestyle (6 months)...")
    pred_b = patient.simulate(lifestyle=scenario_b, months=6)
    print(json.dumps(pred_b, indent=4))
    
    print("\n" + "="*60)
    print("SIMULATION COMPLETE")
    print("="*60)

if __name__ == "__main__":
    demo()
