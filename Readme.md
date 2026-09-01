# AI-Based Ransomware Detection System

A machine learning-based ransomware detection system that combines behavioral analysis with real-time file-system monitoring to identify suspicious ransomware activity at an early stage.

> Academic research project focused on early ransomware detection using machine learning and real-time operating system monitoring.

## Overview

Ransomware typically performs large numbers of file operations while encrypting user data. Instead of relying only on known malware signatures, this project focuses on identifying behavioral patterns associated with ransomware activity.

The system follows a real-time detection pipeline:

```
File System Activity
        ↓
Real-Time Monitoring
        ↓
Behavioral Feature Extraction
        ↓
Feature Normalization
        ↓
Random Forest Classifier
        ↓
Ransomware Probability
        ↓
Detection
        ↓
Response / Damage Control
        ↓
User-Controlled Recovery
```

## Key Features

- Real-time file-system monitoring
- Machine learning-based ransomware detection
- Behavioral feature analysis
- Random Forest classification
- Entropy-based behavioral indicator
- Configurable detection threshold
- Suspicious process identification
- Controlled ransomware simulation
- Automated detection and alerting
- Security event logging
- User-controlled file recovery

## Detection Approach

The system monitors file-system operations within a predefined observation window. The following behavioral indicators are collected:

| Feature | Description |
|---|---|
| Modified Files | Number of files modified during the monitoring window |
| Created Files | Number of newly created files |
| Deleted Files | Number of deleted files |
| Rename Operations | Number of file rename operations |
| Entropy | Estimated entropy-related behavioral indicator |
| Time Window | Monitoring interval used for behavioral aggregation |

These values are converted into a structured feature vector and passed to the trained Random Forest classifier:

```
[Modified Files,
 Created Files,
 Deleted Files,
 Rename Count,
 Entropy,
 Time Window]
```

The classifier produces a probability score representing the likelihood of ransomware activity.

## Machine Learning Model

The project uses a Random Forest classifier to distinguish between benign and ransomware-related behavior.

### Dataset

The model was trained using the publicly available **MLRan** behavioral ransomware dataset, containing labeled benign and ransomware samples.

The dataset was preprocessed before training, including class balancing using **SMOTE** (Synthetic Minority Over-sampling Technique).

The processed dataset contains approximately 20,000 samples and was divided into an 80/20 training-testing split.

### Feature Engineering

The real-time monitoring pipeline converts raw file-system events into numerical behavioral features:

```
File Events
   │
   ├── Create
   ├── Modify
   ├── Delete
   └── Rename
        ↓
Event Aggregation
        ↓
Feature Extraction
        ↓
Normalization
        ↓
Random Forest Prediction
```

The system uses behavioral indicators rather than depending exclusively on malware signatures.

## Real-Time Monitoring

The system uses the **Watchdog** library to monitor file-system events. During each monitoring cycle, file operations are collected and aggregated into a behavioral snapshot.

The monitoring process records:

- File creation
- File modification
- File deletion
- File renaming

The collected events are transformed into the feature vector required by the trained model.

## Detection Threshold

The Random Forest model generates a probability score for ransomware activity. A detection threshold of **0.3** was selected experimentally.

```
Probability < 0.3
        ↓
Benign Activity

Probability ≥ 0.3
        ↓
Potential Ransomware Activity
```

Threshold evaluation showed that:

| Threshold | Observation |
|---|---|
| 0.2 | Higher false-positive rate |
| 0.3 | Best balance of early detection and false positives |
| 0.4 | Delayed detection |
| 0.5 | Lower false positives but increased missed early attacks |

## Response Mechanism

When ransomware-like behavior is detected, the system can initiate a controlled response workflow. The response mechanism identifies suspicious processes and can terminate them using process-management functionality. This is intended to limit further file modification after detection.

## Controlled Ransomware Simulation

For controlled testing, the project includes a ransomware behavior simulation. The simulation uses **Fernet symmetric encryption** to encrypt selected test files.

This allows the detection pipeline to be evaluated against ransomware-like file modification behavior without using real ransomware samples.

> **Important:** The simulation should only be executed inside an isolated test environment using disposable files. Do not run ransomware simulation code against important or production data.

## Recovery Mechanism

After detection, the system provides a user-controlled recovery workflow. The controlled simulation stores the required encryption key and allows encrypted test files to be restored using the corresponding key.

```
Ransomware Simulation
        ↓
File Encryption
        ↓
Behavior Monitoring
        ↓
ML Detection
        ↓
Suspicious Process Response
        ↓
User Recovery Command
        ↓
File Restoration
```

## Results

The Random Forest model demonstrated strong classification performance during evaluation.

| Metric | Result |
|---|---|
| Accuracy | 96% |
| Precision | 96% |
| Recall | 97% |
| F1-Score | 96% |

The research evaluation also reported an average Random Forest accuracy of approximately **95.8% ± 0.8%** across validation folds.

The results indicate that behavioral file-system features can be useful for distinguishing ransomware activity from benign behavior.

## Technology Stack

| Category | Tools |
|---|---|
| Programming | Python |
| Machine Learning | Scikit-learn, Random Forest, SMOTE |
| Monitoring | Watchdog |
| System / Process Management | psutil |
| Cryptography | Fernet (cryptography library) |
| Data Processing | NumPy, Pandas |
| Environment | Windows / Linux, Python 3.x |

## Project Structure

```
Ransomware-Detection-Using-AI/
│
├── data/
│   └── dataset files
│
├── model/
│   └── trained model files
│
├── monitoring/
│   └── real-time monitoring modules
│
├── detection/
│   └── detection and prediction modules
│
├── simulation/
│   └── controlled ransomware simulation
│
├── recovery/
│   └── recovery functionality
│
├── requirements.txt
├── README.md
└── main.py
```

> Update the structure above according to the actual files in the repository.

## Installation

Clone the repository:

```bash
git clone https://github.com/msaad1704/Ransomware-Detection-Using-AI.git
cd Ransomware-Detection-Using-AI
```

Create a virtual environment:

```bash
python -m venv venv
```

Activate it:

```bash
# Windows
venv\Scripts\activate

# Linux / macOS
source venv/bin/activate
```

Install the required dependencies:

```bash
pip install -r requirements.txt
```

## Usage

Run the main detection application:

```bash
python main.py
```

The system will:

1. Start monitoring the selected directory.
2. Capture file-system events.
3. Aggregate behavioral activity.
4. Extract the required features.
5. Generate a prediction using the trained Random Forest model.
6. Evaluate the prediction against the detection threshold.
7. Trigger the appropriate response when suspicious activity is detected.

### Example Detection Workflow

```
Monitoring Started
        ↓
File Activity Detected
        ↓
Behavioral Features Collected
        ↓
Feature Vector Generated
        ↓
Random Forest Prediction
        ↓
Ransomware Probability Calculated
        ↓
Threshold = 0.3
        ↓
Detection Decision
        ↓
Response / Alert
```

## Research

This project is associated with the research work:

**"Early Ransomware Detection using Machine Learning with Real-Time Monitoring and Recovery Mechanism"**

The research investigates the integration of machine learning with operating-system-level file monitoring for early ransomware detection.

### Research Contributions

- Real-time ransomware detection using behavioral features
- Integration of machine learning with OS-level monitoring
- Controlled ransomware encryption simulation
- Damage-control mechanism
- User-controlled recovery workflow

## Limitations

The current implementation has several limitations:

- Evaluation was performed in a controlled/virtual environment.
- The feature set primarily focuses on file-system behavior.
- Entropy is estimated from behavioral indicators rather than calculated directly from file contents.
- The detection threshold is fixed and may require adjustment for different environments.
- The current implementation is designed for a single-machine configuration.
- Network-level ransomware behavior is not currently addressed.
- Advanced ransomware evasion techniques may reduce detection effectiveness.

## Future Improvements

Potential future improvements include:

- Evaluation using larger real-world ransomware datasets
- Additional behavioral and process-level features
- Dynamic detection thresholds
- Advanced anomaly detection
- Network-level ransomware monitoring
- Improved false-positive reduction
- Automated recovery mechanisms
- Multi-host monitoring
- More robust adversarial and evasion testing

## Disclaimer

This project is intended strictly for **educational, research, and defensive cybersecurity purposes**.

The ransomware simulation should only be executed in an isolated environment using disposable test files.

**Never use the simulation or security testing components against systems, files, or networks without explicit authorization.**

## Author

**Mohammad Saad**
B.Tech Computer Science & Engineering (Cyber Security), Bennett University
GitHub: [@msaad1704](https://github.com/msaad1704)

## License

This project is intended for educational and research purposes. Add an appropriate open-source license if you decide to distribute the source code publicly.
