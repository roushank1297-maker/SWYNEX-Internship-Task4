# Task 4 – Document Prototype

## 1. Project Overview
This project documents a simulated sensor monitoring prototype. It uses synthetic practice data for voltage, current and temperature sensors.

## 2. Objective
The objective is to document the prototype workflow, sensor inputs, virtual connections and system limitations.

## 3. Input Fields
- sample_id: Unique sample identifier.
- timestamp: Date and time of sample.
- sensor: Sensor type.
- value: Recorded sensor value.
- threshold: Defined threshold value.
- status: Current sample status.

## 4. Virtual Wiring
The simulated sensor monitoring system consists of:
- Sensor input module
- Data processing module
- Threshold checking module
- Status output module

Sensor values are provided through practice data. The processing module compares values with thresholds and records the resulting status.

## 5. Hardware and Software Limitations
- No physical hardware is connected.
- Sensor readings are simulated.
- Results depend on the supplied practice dataset.
- Real-time hardware performance is not tested.
- The prototype is for educational purposes only.

## 6. Validation
Three validation cases are required:
- T01: Normal input
- T02: Missing or empty input
- T03: Constraint violation

Expected results, observed results and evidence will be recorded after testing.

## 7. Conclusion
This prototype provides a documented workflow for a simulated sensor monitoring system. It demonstrates input handling, threshold checking and validation without physical deployment.