import os
import json
import random
import pandas as pd
import numpy as np
from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas

BASE_DIR = "Hackathon_Project"
N_ROWS = 5500 # The new enterprise scale

def create_folders():
    directories = ["changes", "Docs", "Excel", "KnowledgeGraph", "Outputs", "Versions"]
    for d in directories:
        os.makedirs(os.path.join(BASE_DIR, d), exist_ok=True)
    print(f"[1/6] Enterprise Directory Structure Built: {BASE_DIR}/...")

def generate_massive_excel():
    excel_dir = os.path.join(BASE_DIR, "Excel")
    print(f"      -> Generating 8 Ultra-Wide Excel Datasets ({N_ROWS} rows each)...")

    def rand_dates(n):
        start = pd.to_datetime('2023-01-01')
        return [start + pd.Timedelta(days=random.randint(0, 1000)) for _ in range(n)]

    # --- FILE 1: Battery BOM (5500 rows) ---
    fst_count = N_ROWS - 192
    bom_ids = [f"CELL-{i:03d}" for i in range(1, 193)] + [f"FST-{i:05d}" for i in range(1, fst_count + 1)]
    df1 = pd.DataFrame({
        "Part_ID": bom_ids,
        "Description": ["800V Li-Ion Cell"]*192 + ["Titanium M6 Fastener"]*fst_count,
        "Qty_Per_Pack": [1]*192 + [random.randint(2,8) for _ in range(fst_count)],
        "Supplier": np.random.choice(["LG Chem", "Panasonic", "Bosch", "Fastenal", "3M"], N_ROWS),
        "Unit_Cost_USD": np.round(np.random.uniform(0.1, 150.0, N_ROWS), 2),
        "Weight_g": np.round(np.random.uniform(5.0, 950.0, N_ROWS), 1),
        "Material_Category": np.random.choice(["Lithium", "Metal", "Plastic", "Composite"], N_ROWS),
        "Lifecycle_Status": ["ACTIVE"] * N_ROWS,
        "Max_Temp_C": np.random.choice([60, 85, 105, 125], N_ROWS),
        "Min_Temp_C": [-40] * N_ROWS,
        "IP_Rating": np.random.choice(["IP67", "IP6K9K", "None"], N_ROWS),
        "Revision": np.random.choice(["A", "B", "C1", "D2"], N_ROWS),
        "Failure_Rate_PPM": np.round(np.random.uniform(0.1, 5.0, N_ROWS), 2),
        "Warranty_Months": [96] * N_ROWS,
        "RoHS_Compliant": [True] * N_ROWS
    })
    df1.to_excel(f"{excel_dir}/1_Battery_BOM_Full.xlsx", index=False)

    # --- FILE 2: Thermal System Micro-BOM (5500 rows) ---
    df2 = pd.DataFrame({
        "Component_ID": [f"TMS-PART-{i:05d}" for i in range(1, N_ROWS + 1)],
        "Category": np.random.choice(["O-Ring", "Coolant Hose", "Micro-Valve", "Sensor Bracket", "Thermal Pad"], N_ROWS),
        "Material": np.random.choice(["EPDM", "Silicone", "Aluminum", "Copper", "Graphite"], N_ROWS),
        "Thermal_Conduct_W_mK": np.round(np.random.uniform(0.1, 400.0, N_ROWS), 2),
        "Max_Pressure_bar": np.round(np.random.uniform(2.0, 15.0, N_ROWS), 1),
        "Coolant_Compatibility": ["Glycol 50/50"] * N_ROWS,
        "Flow_Restriction_kPa": np.round(np.random.uniform(0.1, 5.0, N_ROWS), 2),
        "Supplier_Part_Number": [f"SUP-{random.randint(10000, 99999)}" for _ in range(N_ROWS)],
        "Stock_Quantity": np.random.randint(100, 5000, N_ROWS),
        "Lead_Time_Days": np.random.randint(14, 120, N_ROWS),
        "Critical_Path_Item": np.random.choice([True, False], N_ROWS, p=[0.1, 0.9]),
        "Last_Audited": rand_dates(N_ROWS)
    })
    df2.to_excel(f"{excel_dir}/2_Thermal_System_Micro_BOM.xlsx", index=False)

    # --- FILE 3: Inverter PCB Netlist (5500 rows) ---
    df3 = pd.DataFrame({
        "Trace_ID": [f"NET-{i:05d}" for i in range(1, N_ROWS + 1)],
        "Source_Component": [f"U{random.randint(1,200)}" for _ in range(N_ROWS)],
        "Dest_Component": [f"C{random.randint(1,500)}" for _ in range(N_ROWS)],
        "Signal_Type": np.random.choice(["PWM_Gate", "Phase_Current", "DC_Bus", "GND", "Sensor_Analog"], N_ROWS),
        "Voltage_Level": np.random.choice([3.3, 5.0, 12.0, 400.0, 800.0], N_ROWS),
        "Max_Current_A": np.round(np.random.uniform(0.01, 300.0, N_ROWS), 2),
        "Trace_Width_mm": np.round(np.random.uniform(0.1, 5.0, N_ROWS), 2),
        "Trace_Length_mm": np.round(np.random.uniform(1.0, 150.0, N_ROWS), 1),
        "Impedance_Ohm": np.round(np.random.uniform(0.001, 50.0, N_ROWS), 3),
        "Layer": np.random.choice(["Top", "Bottom", "Inner_1", "Inner_2", "Inner_3", "Inner_4"], N_ROWS),
        "Keepout_Zone_Violate": [False] * N_ROWS,
        "EMI_Shielding_Req": np.random.choice([True, False], N_ROWS),
        "Crosstalk_Risk_Pct": np.round(np.random.uniform(0.1, 4.5, N_ROWS), 2),
        "Passed_DRC": [True] * N_ROWS
    })
    df3.to_excel(f"{excel_dir}/3_Inverter_PCB_Netlist.xlsx", index=False)

    # --- FILE 4: DTC Master Lookup (5500 rows) ---
    N_DTC = N_ROWS - 2
    dtc_codes = [f"P{i:04X}" for i in range(1, N_DTC + 1)] + ["P0A80", "U0111"]
    df4 = pd.DataFrame({
        "DTC_Code": dtc_codes,
        "Hex_Code": [f"0x{c}" for c in dtc_codes],
        "Description": [f"OEM Specific Powertrain Fault {i}" for i in range(1, N_DTC + 1)] + ["Replace Hybrid Battery Pack", "Lost Comm With BMS"],
        "Severity": list(np.random.choice(["LOW", "MEDIUM", "HIGH", "CRITICAL"], N_DTC, p=[0.7, 0.20, 0.08, 0.02])) + ["CRITICAL", "HIGH"],
        "System": np.random.choice(["BMS", "Inverter", "Thermal", "OBC", "VCU"], N_ROWS),
        "MIL_Illumination": np.random.choice([True, False], N_ROWS),
        "Limp_Mode_Trigger": np.random.choice([True, False], N_ROWS, p=[0.1, 0.9]),
        "Contactor_Open_Req": np.random.choice([True, False], N_ROWS, p=[0.02, 0.98]),
        "Clearing_Condition": np.random.choice(["Key_Cycle", "Self_Heal", "Dealership_Tool_Only"], N_ROWS),
        "Freeze_Frame_Req": [True] * N_ROWS,
        "Associated_CAN_ID": [f"0x{random.randint(100, 2047):03X}" for _ in range(N_ROWS)],
        "Resolvable_By_OTA": np.random.choice([True, False], N_ROWS),
        "First_Seen_Date": rand_dates(N_ROWS),
        "Engineer_Owner": np.random.choice(["John D.", "Sarah K.", "Mike R.", "Elena V.", "Wei C."], N_ROWS),
        "Customer_App_Message": ["Contact Service"] * N_ROWS,
        "NHTSA_Reportable": np.random.choice([True, False], N_ROWS, p=[0.01, 0.99])
    })
    df4.to_excel(f"{excel_dir}/4_DTC_Master_Lookup.xlsx", index=False)

    # --- FILE 5: Vehicle Wiring Netlist (5500 rows) ---
    df5 = pd.DataFrame({
        "Wire_ID": [f"W-{i:05d}" for i in range(1, N_ROWS + 1)],
        "Source_Pin": [f"CONN_A_PIN_{random.randint(1,128)}" for _ in range(N_ROWS)],
        "Dest_Pin": [f"CONN_B_PIN_{random.randint(1,128)}" for _ in range(N_ROWS)],
        "Gauge_AWG": np.random.choice([22, 20, 18, 16, 14, 12, 10, 0, 4], N_ROWS),
        "Color": np.random.choice(["RED", "BLK", "BLU", "YEL", "GRN/YEL", "WHT", "BRN", "ORG"], N_ROWS),
        "Max_Current_A": np.round(np.random.uniform(0.5, 400.0, N_ROWS), 1),
        "Resistance_Ohm_m": np.round(np.random.uniform(0.0001, 0.05, N_ROWS), 5),
        "Length_mm": np.random.randint(50, 5000, N_ROWS),
        "Insulation_Type": np.random.choice(["PVC", "PTFE", "XLPE", "Silicone"], N_ROWS),
        "Shielded": np.random.choice([True, False], N_ROWS),
        "Routing_Zone": np.random.choice(["Cabin", "Underbody", "Motor_Bay", "HV_Battery"], N_ROWS),
        "Bend_Radius_Min_mm": np.random.randint(10, 100, N_ROWS),
        "Connector_A_Type": np.random.choice(["Molex", "TE", "Amphenol", "Aptiv"], N_ROWS),
        "Connector_B_Type": np.random.choice(["Molex", "TE", "Amphenol", "Aptiv"], N_ROWS)
    })
    df5.to_excel(f"{excel_dir}/5_Vehicle_Wiring_Netlist.xlsx", index=False)

    # --- FILE 6: Sensor Calibration Sweep (5500 rows) ---
    # 5 sensors * 1100 temp steps = 5500 rows
    temps = np.linspace(-40, 150, int(N_ROWS / 5)) 
    sensors = ["NTC_10k", "PT100", "PT1000", "K_Type_TC", "IR_NonContact"]
    df6_data = []
    for s in sensors:
        for t in temps:
            df6_data.append({
                "Sensor_Type": s,
                "Temp_C": np.round(t, 2),
                "Temp_F": np.round((t * 9/5) + 32, 2),
                "Nominal_Output": np.round(random.uniform(0.1, 5.0) if "TC" in s else random.uniform(100, 100000), 3),
                "Tolerance_Min": np.round(random.uniform(-1.0, -0.1), 2),
                "Tolerance_Max": np.round(random.uniform(0.1, 1.0), 2),
                "ADC_12bit_Val": random.randint(0, 4095),
                "ADC_16bit_Val": random.randint(0, 65535),
                "Temp_Coeff": np.round(random.uniform(0.001, 0.05), 4),
                "Drift_per_Year_Pct": np.round(random.uniform(0.01, 0.5), 2),
                "Latency_ms": random.randint(1, 50),
                "Self_Heating_Err_C": np.round(random.uniform(0.01, 0.5), 3),
                "Max_Excitation_mA": np.round(random.uniform(1.0, 10.0), 1),
                "Package_Type": np.random.choice(["SMD", "Probe", "Ring_Lug", "Screw_In"])
            })
    pd.DataFrame(df6_data).to_excel(f"{excel_dir}/6_Sensor_Calibration_Sweep.xlsx", index=False)

    # --- FILE 7: Batch Manufacturing Metrics (5500 rows) ---
    df7 = pd.DataFrame({
        "Batch_ID": [f"BATCH-2026-{i:05d}" for i in range(1, N_ROWS + 1)],
        "Supplier": np.random.choice(["LG Chem", "SK On", "CATL", "Panasonic", "BYD"], N_ROWS),
        "Production_Date": rand_dates(N_ROWS),
        "Pass_Yield_Percent": np.round(np.random.normal(98.5, 1.2, N_ROWS), 2),
        "Defect_Count": np.random.randint(0, 50, N_ROWS),
        "Primary_Defect_Type": np.random.choice(["Tab_Weld_Fail", "Separator_Align", "Electrolyte_Leak", "Visual_Scratch", "None"], N_ROWS),
        "Auditor_ID": [f"AUD-{random.randint(10,999)}" for _ in range(N_ROWS)],
        "Factory_Location": np.random.choice(["Nevada", "Wroclaw", "Nanjing", "Georgia", "Giga Texas"], N_ROWS),
        "Humidity_Percent": np.round(np.random.normal(45.0, 5.0, N_ROWS), 1),
        "Ambient_Temp_C": np.round(np.random.normal(22.0, 2.0, N_ROWS), 1),
        "Calibration_Status": ["PASS"] * N_ROWS,
        "Shift": np.random.choice(["Morning", "Evening", "Night"], N_ROWS),
        "Raw_Material_Lot": [f"LOT-{random.randint(10000,99999)}" for _ in range(N_ROWS)],
        "Shipping_Cont_ID": [f"CONT-{random.randint(1000,9999)}" for _ in range(N_ROWS)]
    })
    df7.to_excel(f"{excel_dir}/7_Batch_Manufacturing_Metrics.xlsx", index=False)

    # --- FILE 8: Historical Warranty Claims (5500 rows) ---
    df8 = pd.DataFrame({
        "Claim_ID": [f"CLM-{random.randint(1000000, 9999999)}" for _ in range(N_ROWS)],
        "VIN": [f"1G1FY6S08R4{random.randint(100000, 999999)}" for _ in range(N_ROWS)],
        "Claim_Date": rand_dates(N_ROWS),
        "DTC_Code_Trigger": np.random.choice(dtc_codes, N_ROWS),
        "Dealership_ID": [f"DLR-{random.randint(100, 9999)}" for _ in range(N_ROWS)],
        "Vehicle_Mileage": np.random.randint(100, 150000, N_ROWS),
        "Customer_Complaint": np.random.choice(["Check Engine Light", "Reduced Power", "Won't Charge", "AC Blowing Warm", "Noise from rear", "Thermal Event Warning"], N_ROWS),
        "Parts_Replaced": np.random.choice(["Coolant Pump", "HV Battery Module", "Inverter", "Contactor", "None - SW Update", "Wiring Harness"], N_ROWS),
        "Labor_Hours": np.round(np.random.uniform(0.5, 30.0, N_ROWS), 1),
        "Labor_Rate_USD": [150.0] * N_ROWS,
        "Parts_Cost_USD": np.round(np.random.uniform(0.0, 15000.0, N_ROWS), 2),
        "Approved_By": ["Auto-Approve System"] * N_ROWS,
        "Root_Cause_Category": np.random.choice(["Hardware Failure", "Software Bug", "Wear & Tear", "Customer Abuse", "Unknown"], N_ROWS),
        "Weather_Condition": np.random.choice(["Hot", "Cold", "Rain", "Snow", "Mild", "Extreme Heat"], N_ROWS),
        "Hardware_Rev": np.random.choice(["Rev A", "Rev B", "Rev C", "Rev D"], N_ROWS)
    })
    df8.to_excel(f"{excel_dir}/8_Historical_Warranty_Claims.xlsx", index=False)
    
    print(f"[2/6] 8 Data Lakes successfully generated (Total rows: {N_ROWS * 8}).")

def generate_massive_pdfs():
    doc_dir = os.path.join(BASE_DIR, "Docs")
    print("      -> Generating 8 Multi-page Engineering PDFs (500+ lines each)...")
    
    titles = [
        "1_Engineering_Safety_Requirements",
        "2_Field_Service_Logs_Q3",
        "3_CAN_Bus_Message_Matrix",
        "4_Thermal_Runaway_Mitigation_SOP",
        "5_High_Voltage_Interlock_Loop_Specs",
        "6_Cell_Degradation_Empirical_Models",
        "7_Inverter_IGBT_Stress_Testing",
        "8_Warranty_Claims_Report_Q2"
    ]
    
    for idx, title in enumerate(titles):
        c = canvas.Canvas(f"{doc_dir}/{title}.pdf", pagesize=letter)
        y = 750
        c.drawString(50, y, f"DOCUMENT: {title.replace('_', ' ').upper()}")
        y -= 30
        
        # 500 lines per PDF to ensure massive unstructured text footprint
        for i in range(1, 501):
            if "Safety" in title and i == 42:
                line = "REQ-0042: Max allowable delta between cell temperatures is 5.0C before pack isolation."
            elif "Safety" in title and i == 88:
                line = "REQ-0088: Sensor reading below -50C indicates wire harness shear (U0111)."
            elif "Service" in title and i == 5:
                line = "Log SR-2026-8891: Pulled P0A80. Driver complained heater failed. Suspect coolant pump."
            else:
                line = f"Spec {i:04d}: Technical parameter validation for subsystem {random.randint(100, 999)}: {random.random()}"
            
            c.drawString(50, y, line)
            y -= 15
            if y < 50:
                c.showPage()
                y = 750
        c.save()
    print("[3/6] 8 Massive PDF manuals generated.")

def generate_versions_and_changes():
    ver_dir = os.path.join(BASE_DIR, "Versions")
    chg_dir = os.path.join(BASE_DIR, "changes")
    print("      -> Generating 8 Timeline States (>5,000 parameters) and 8 ECRs...")

    for v in range(1, 9):
        # We simulate 192 cells, but inject 4,800 telemetry parameters to hit the 5,000 parameter constraint
        state = {
            "timestamp": f"2026-07-0{v}T08:00:00Z", 
            "version": f"v{v}", 
            "pack_voltage": 768.0, 
            "pack_current": random.uniform(-100, 200),
            "high_res_telemetry_buffer": np.random.normal(3.5, 0.1, 4800).tolist(), 
            "cells": {}
        }
        for i in range(1, 193):
            cell_id = f"CELL-{i:03d}"
            if v == 8 and i == 42:
                state["cells"][cell_id] = {"v": 4.65, "t": 68.5, "r": 5.8, "bal": True}
            elif v == 8 and i == 88:
                state["cells"][cell_id] = {"v": -1.0, "t": -100.0, "r": -1.0, "bal": False}
            else:
                base_r = 1.2 + (v * 0.02)
                state["cells"][cell_id] = {"v": round(random.uniform(4.0, 4.2), 3), "t": round(random.uniform(25.0, 30.0), 1), "r": round(base_r, 3)}
        with open(f"{ver_dir}/v{v}_state.json", "w") as f: json.dump(state, f, indent=2)

    topics = [
        "Sensor_Bypass", "Coolant_Flow_Rate_Adjust", "IGBT_Switching_Freq", 
        "HVIL_Debounce_Time", "Cell_Balancing_Threshold", "Charge_Current_Derate", 
        "Contactor_Weld_Detection", "CAN_Timeout_Limits"
    ]
    for idx, topic in enumerate(topics, 1):
        ecr = {
            "ECR_ID": f"ECR-99{idx}",
            "description": f"Requesting updates to {topic.replace('_', ' ')} based on recent fleet telemetry.",
            "author": "Systems Eng Dept",
            "priority": "HIGH" if idx == 1 else "MEDIUM",
            "impact_scope": "Global Fleet"
        }
        with open(f"{chg_dir}/ECR_99{idx}_{topic}.json", "w") as f: json.dump(ecr, f, indent=2)
    print("[4/6] 8 Massive Version states and 8 Change Requests generated.")

def generate_federated_graphs():
    kg_dir = os.path.join(BASE_DIR, "KnowledgeGraph")
    print("      -> Generating 8 Expanded Federated Knowledge Graphs...")
    
    domains = ["cells", "thermal", "inverter", "hvil", "comms", "software", "suppliers", "master_index"]
    
    for domain in domains:
        relationships = {}
        # Expanded to 250 nodes per graph for heavier traceability simulation
        for i in range(1, 251):
            relationships[f"{domain.upper()}_NODE_{i:03d}"] = {
                "connected_components": [f"{domain.upper()}_NODE_{random.randint(1,250)}" for _ in range(5)],
                "connected_documents": [f"{random.randint(1,8)}_Document.pdf"]
            }
            
        if domain in ["master_index", "cells"]:
            relationships["CELL-042"] = {"connected_components": ["THM-042", "HV_PACK"], "connected_documents": ["1_Engineering_Safety_Requirements.pdf"]}
            relationships["CELL-088"] = {"connected_documents": ["ECR_991_Sensor_Bypass.json"]}
            relationships["THM-088"] = {"connected_documents": ["2_Field_Service_Logs_Q3.pdf"]}
            
        with open(f"{kg_dir}/graph_{domain}.json", "w") as f: json.dump(relationships, f, indent=2)
    print("[5/6] 8 Federated Knowledge Graphs locked.")

def seed_outputs():
    out_dir = os.path.join(BASE_DIR, "Outputs")
    print("      -> Seeding 8 Historical AI Output Reports...")
    for i in range(1, 9):
        report = {
            "Report_ID": f"REP-2026-0{i}",
            "Status": "RESOLVED",
            "Artifacts_Impacted": random.randint(5, 50),
            "Auto_Generated_Tickets": [f"JIRA-{random.randint(10000, 99999)}" for _ in range(5)]
        }
        with open(f"{out_dir}/Historical_Impact_Report_v{i}.json", "w") as f: json.dump(report, f, indent=2)
    print("[6/6] 8 Output seeds generated.")

if __name__ == "__main__":
    print("Executing Phase 1: 5000+ PARAMETER DATA LAKE GENERATION...")
    create_folders()
    generate_massive_excel()
    generate_massive_pdfs()
    generate_versions_and_changes()
    generate_federated_graphs()
    seed_outputs()
    
    print("\n✓ SUCCESS: Production-Scale Files Generated.")