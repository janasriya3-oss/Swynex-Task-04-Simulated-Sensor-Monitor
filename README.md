# ⚡ Simulated Sensor Monitor

### Task 04 | Swynex Embedded Systems Internship

**A software-based sensor monitoring prototype designed to demonstrate simulated sensor data flow, input validation, system documentation, and structured test execution.**

---

## 🚀 1. Project Overview

The **Simulated Sensor Monitor** is a software-based prototype developed as part of Task 04 – Document Prototype under the Swynex Embedded Systems Internship.

The main purpose of this project is to demonstrate how sensor readings can be represented, organized, processed, and validated within a simulated embedded systems environment.

In a typical embedded system, sensors collect information from the surrounding environment and provide readings to a processing unit. These readings may need to be checked before they are used by other parts of the system.

This project represents that basic workflow through fictional sensor data and a Python-based validation program. It provides a simple way to understand the relationship between sensor inputs, data handling, validation logic, and test results without requiring physical hardware.

The prototype focuses on three simulated sensor categories:

- ⚡ **Voltage Sensor:** Represents simulated voltage readings.
- 🔌 **Current Sensor:** Represents simulated current readings.
- 🌡️ **Temperature Sensor:** Represents simulated temperature readings.

All readings used in this project come from fictional practice data. They are intended for educational and testing purposes only.

### Project Details

| Category | Description |
|---|---|
| Project Name | Simulated Sensor Monitor |
| Internship Program | Swynex Embedded Systems Internship |
| Task | Task 04 – Document Prototype |
| Project Type | Software Simulation |
| Domain | Embedded Systems |
| Data Source | Fictional Practice Dataset |
| Main Language | Python |
| Data Formats | CSV and JSON |
| Documentation | Word and PDF |

---

## 🎯 2. Project Objectives

The primary objective is to create a documented software prototype that explains the basic workflow of a simulated sensor monitoring system.

The project aims to:

1. **Understand sensor data representation:** Work with sample readings representing voltage, current, and temperature.
2. **Organize input data:** Use structured CSV and JSON files to represent sensor information.
3. **Implement input validation:** Check whether incoming records contain the required information and follow the prototype's validation rules.
4. **Identify invalid inputs:** Detect missing fields, unsupported values, and constraint violations.
5. **Perform test execution:** Run predefined test scenarios and record their outcomes.
6. **Document the architecture:** Explain the logical flow between simulated sensors, the data interface, validation module, and test output.
7. **Maintain project structure:** Organize documentation, source files, test results, and reference materials for easy review.

---

## 🏗️ 3. System Architecture

The prototype follows a simple logical architecture consisting of four main stages.

```text
       SIMULATED SENSORS
                |
                v
         DATA INTERFACE
                |
                v
       VALIDATION MODULE
                |
                v
       TEST RESULTS OUTPUT
```

### Component Explanation

**1. Simulated Sensors**

This stage represents the source of sensor readings. The prototype uses fictional voltage, current, and temperature values instead of collecting measurements from physical sensors.

**2. Data Interface**

The data interface represents the input layer through which sensor information is supplied to the validation program. The project uses structured CSV and JSON files to represent this information.

**3. Validation Module**

The validation module checks the input records using Python. It verifies required fields, supported sensor categories, status values, timestamp format, and numeric constraints.

**4. Test Results Output**

After validation, the program records the results of the test execution. The output files help identify whether each test scenario passed or failed and provide a record of the validation process.

*Note: This architecture represents logical software connections. It does not represent actual electrical wiring or a physical hardware implementation.*

---

## 🔄 4. System Workflow

The prototype follows a structured data-processing workflow.

1. **Input preparation:** Sample sensor records are prepared using the supplied practice dataset and test input file.
2. **Data loading:** The validation program reads the input data from the specified files.
3. **Field checking:** The program checks whether the required data fields are available and contain values.
4. **Format checking:** Timestamp and numeric fields are checked against the documented prototype rules.
5. **Constraint checking:** Sensor categories, status values, and numeric values are checked for supported entries.
6. **Test execution:** The predefined validation scenarios are executed.
7. **Result generation:** The program generates execution results and a log for review.

This workflow demonstrates how a basic software validation layer can help identify incorrect or incomplete sensor records before further processing.

---

## 🧪 5. Validation and Testing

Testing is an important part of this prototype because sensor data must follow the expected input structure before it can be processed reliably.

Three predefined test scenarios are included.

| Test ID | Test Scenario | Expected Behaviour |
|---|---|---|
| T01 | Normal Input | Accept valid data |
| T02 | Missing or Empty Input | Reject incomplete data |
| T03 | Constraint Violation | Reject invalid values |

### Test Case Details

**T01 – Normal Input**

This test checks whether the validation program accepts a correctly structured input record.

The input is expected to contain all required fields, supported sensor and status values, a valid timestamp, and acceptable numeric values.

**Expected result:** The input should be accepted.

**T02 – Missing or Empty Input**

This test checks how the program handles incomplete records.

A required field may be missing or contain an empty value. The validation program should identify the issue rather than treating the record as valid.

**Expected result:** The incomplete input should be rejected.

**T03 – Constraint Violation**

This test checks whether the program rejects values that violate the prototype's documented numeric constraints.

For example, a negative sensor value is used to test the non-negative value rule.

**Expected result:** The invalid input should be rejected.

### Validation Execution Summary

| Validation Item | Result |
|---|---|
| Practice Dataset Records | 24 checked |
| Invalid Dataset Records | 0 |
| T01 – Normal Input | PASS |
| T02 – Missing Input | PASS |
| T03 – Constraint Violation | PASS |

**Overall result:** All three test scenarios and the 24-record dataset check passed under the documented prototype validation rules.

Here, a test passing means the program behaved as expected. For example, T02 and T03 pass when the invalid input is correctly rejected.

---

## 🔍 6. Data Validation Rules

The Python validation program checks the following conditions:

| Field / Rule | Validation |
|---|---|
| sample_id | Required and non-empty |
| timestamp | Required and ISO-8601 format |
| sensor | Must be voltage, current, or temperature |
| value | Must be numeric, finite, and non-negative |
| threshold | Must be numeric, finite, and non-negative |
| status | Must be open, pending, or closed |

### Why Is Validation Important?

Input validation helps prevent incomplete or unsuitable records from being treated as valid sensor data.

For example:

- A missing sensor name makes it difficult to identify the source category.
- An invalid timestamp makes it difficult to interpret when a reading was recorded.
- A non-numeric value cannot be handled as a numeric measurement.
- A negative value violates the prototype's chosen non-negative constraint.

The rules above are documented assumptions used by this software prototype. They should not be interpreted as formal hardware specifications or requirements supplied by the original data dictionary.

---

## 🛠️ 7. Technologies and Tools Used

| Technology / Tool | Purpose |
|---|---|
| Python | Implements the validation logic |
| CSV | Stores structured practice sensor records |
| JSON | Represents test input data |
| Microsoft Word | Creates editable project documentation |
| PDF | Provides a shareable documentation copy |
| GitHub | Hosts and organizes the project repository |

The validation script uses Python's standard library and does not require additional external Python packages.

---

## 📂 8. Repository Structure

The repository is organized into separate folders so that documentation, test execution files, evidence, and reference materials can be located easily.

```text
SWYNEX_TASK_04/
│
├── 01_Documentation/
│   ├── Prototype_Documentation.docx
│   ├── Prototype_Documentation.pdf
│   └── architecture_diagram.png
│
├── 02_Test_Execution/
│   ├── validate_sensor_data.py
│   ├── test-input.json
│   ├── execution-results.csv
│   ├── execution-log.txt
│   └── validation-template-completed.csv
│
├── 03_Evidence/
│   └── test-execution-record.txt
│
├── 04_Source_and_Reference/
│   ├── task-brief.pdf
│   ├── learning-guide.pdf
│   ├── data-dictionary.csv
│   ├── mock-input.json
│   ├── practice-data.csv
│   ├── validation-template.csv
│   └── submission-checklist.pdf
│
├── README.md
├── SUBMISSION_CHECKLIST_REVIEW.txt
```

### Folder Description

- **01_Documentation:** Contains the project explanation, editable Word document, PDF documentation, and architecture diagram.
- **02_Test_Execution:** Contains the Python validation program, test input, generated results, and execution records.
- **03_Evidence:** Contains the recorded test execution evidence.
- **04_Source_and_Reference:** Contains the original task materials and practice datasets used for the prototype.

---

## ⚙️ 9. How to Run the Validation Program

### Prerequisites

- Python 3.9 or later.
- A computer with a terminal or command prompt.
- No external Python packages are required.

### Step 1: Open the Project

Download or clone the repository and open its project folder.

### Step 2: Navigate to the Test Execution Folder

```bash
cd 02_Test_Execution
```

### Step 3: Run the Validation Script

```bash
python validate_sensor_data.py --input ../04_Source_and_Reference/practice-data.csv --tests test-input.json --output execution-results.csv
```

### Step 4: Review the Results

After execution, review the generated output files:

- `execution-results.csv` – Contains the recorded test execution results.
- `execution-log.txt` – Contains the execution log, where available.

These files provide a record of the validation run and help verify the program's behaviour.

---

## 📊 10. Project Outputs

The prototype produces and maintains several outputs for documentation and review.

**Python Validation Script**

Contains the logic used to check the sensor records and execute the predefined test scenarios.

**Execution Results CSV**

Stores the outcomes of the test execution in a structured format.

**Execution Log**

Provides a textual record of the program execution.

**Completed Validation Template**

Records the expected behaviour, observed outcome, pass/fail status, and supporting evidence for the predefined tests.

**Architecture Diagram**

Provides a visual representation of the logical system workflow.

Together, these outputs make the prototype easier to understand, review, and reproduce.

---

## ⚠️ 11. Project Scope and Limitations

This project is developed as an educational software prototype. It demonstrates data representation and validation rather than a complete hardware-based monitoring system.

The following limitations apply:

- No physical sensors are connected.
- No ESP32, Arduino, or other microcontroller is used in the implementation.
- No GPIO configuration or electrical wiring is implemented.
- All sensor readings are fictional practice values.
- No real-time sensor measurements are collected.
- No live graphical dashboard is implemented.
- The validation rules are prototype assumptions and are not certified hardware specifications.

These limitations define the current scope of the project and distinguish implemented features from possible future developments.

---

## 🔮 12. Future Enhancements

The prototype can be extended in several ways in future versions.

**1. Hardware Integration**

Connect actual sensors to an ESP32 or Arduino board to collect physical measurements.

**2. Real-Time Monitoring**

Implement a system that continuously receives and processes sensor readings.

**3. Graphical Dashboard**

Develop a user interface to display voltage, current, and temperature readings in a visual format.

**4. Historical Data Storage**

Store sensor readings over time to support historical review and analysis.

**5. Threshold-Based Alerts**

Introduce alert mechanisms when sensor readings cross configured threshold values.

**6. Improved Data Visualization**

Display readings using charts and graphs to make changes and patterns easier to understand.

These are proposed enhancements only; they are not part of the current implementation.

---

## 📌 13. Key Learning Outcomes

Through this project, the following concepts are demonstrated:

- Basic understanding of simulated sensor monitoring workflows.
- Representation of sensor data using CSV and JSON.
- Use of Python for structured input validation.
- Identification of missing and invalid input values.
- Design of basic software validation test cases.
- Recording and reviewing test execution results.
- Preparation of technical documentation.
- Organization of project files for version control and review.

The project provides a foundation for understanding how software components can support an embedded sensor monitoring workflow.

---

## 👨‍💻 14. Project Information

**Program:** Swynex Embedded Systems Internship  
**Task:** Task 04 – Document Prototype  
**Project:** Simulated Sensor Monitor  
**Domain:** Embedded Systems  
**Implementation Type:** Software-Based Simulation  

---

*This project is an educational prototype developed using fictional practice data. It is intended for learning and demonstration purposes and is not a production-ready or hardware-deployed sensor monitoring system.*
