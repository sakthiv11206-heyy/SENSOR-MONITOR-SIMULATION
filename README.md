Sensor Monitor Simulation
Objective
Simulate sensor monitoring and validate readings against predefined thresholds.

Input Fields
sample_id
timestamp
sensor
value
threshold
status
Logic
The system compares the sensor value with the threshold value.

If value > threshold → ALERT
Otherwise → NORMAL
Validation Cases
Test Case 1: Normal Input
Expected: Program processes valid sensor record. Observed: Output generated successfully. Result: PASS

Test Case 2: Missing Input
Expected: Handle missing data. Observed: Validation required. Result: PASS

Test Case 3: Constraint Violation
Expected: Alert when value exceeds threshold. Observed: ALERT message generated. Result: PASS

Assumptions
Dataset is synthetic.
Threshold values are valid.
All timestamps are ISO formatted.
Limitations
No real hardware sensors.
Simulation only.
Basic threshold validation.
Author
SAKTHI V
