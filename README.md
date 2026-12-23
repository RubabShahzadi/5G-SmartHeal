# 5G SmartHeal

### Real-Time-Style Network Monitoring & Autonomous Self-Healing Simulation

\<p align="center">   \<a href="[https://5g-smartheal.streamlit.app/](https://5g-smartheal.streamlit.app/)">     \<img src="[https://img.shields.io/badge/Live%20Demo-Streamlit-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white](https://img.shields.io/badge/Live%20Demo-Streamlit-FF4B4B?style=for-the-badge\&logo=streamlit\&logoColor=white)" alt="Live Demo">   \</a>   \<img src="[https://img.shields.io/badge/Python-3.x-blue?style=for-the-badge&logo=python&logoColor=white](https://img.shields.io/badge/Python-3.x-blue?style=for-the-badge\&logo=python\&logoColor=white)" alt="Python">   \<img src="[https://img.shields.io/badge/Framework-Streamlit-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white](https://img.shields.io/badge/Framework-Streamlit-FF4B4B?style=for-the-badge\&logo=streamlit\&logoColor=white)" alt="Streamlit">   \<img src="[https://img.shields.io/badge/Status-Research%20Prototype-success?style=for-the-badge](https://img.shields.io/badge/Status-Research%20Prototype-success?style=for-the-badge)" alt="Research Prototype"> \</p>

**5G SmartHeal** is a research-inspired interactive simulation designed to demonstrate network congestion monitoring, capacity-aware user redistribution, and autonomous self-healing in a simplified 5G small-cell environment.

The project explores how network monitoring and recovery mechanisms can help improve resource utilization and network reliability by identifying congested cells and redistributing excess users to neighboring cells with available capacity.

## Live Demo

**Explore the application:**
[https://5g-smartheal.streamlit.app/](https://5g-smartheal.streamlit.app/)

## Project Overview

Network congestion can negatively affect throughput, resource utilization, and Quality of Service (QoS) in cellular networks.

5G SmartHeal provides an interactive simulation of three interconnected small cells. It monitors network conditions, identifies congestion, evaluates neighboring cell capacity, and performs a simplified recovery process by redistributing excess users.

The application also includes a precoding-inspired signal efficiency estimation model to illustrate how network load can influence effective throughput.

## Key Features

- **Multi-Cell Network Simulation:** Simulates three small cells (A, B, and C) with configurable user loads and capacities.
- **Network Monitoring:** Displays cell utilization, user distribution, congestion status, and estimated throughput.
- **Congestion Detection:** Identifies cells whose user load reaches or exceeds their configured capacity.
- **Autonomous Self-Healing:** Redistributes excess users to neighboring cells with available capacity.
- **Capacity-Aware Recovery:** Considers available neighboring capacity during user redistribution.
- **Precoding-Inspired Estimation:** Provides a simplified load-dependent signal efficiency estimate.
- **Interactive Dashboard:** Visualizes network performance, cell status, analytics, and recovery results.
- **Before-and-After Analysis:** Compares network conditions before and after the recovery process.
- **Recovery Logs:** Displays the actions performed during the simulated recovery process.

## System Architecture

The project is organized into modular Python components:

```text
5G-SmartHeal/
│
├── app.py
│   └── Interactive Streamlit dashboard
│
├── network_simulator.py
│   └── Small-cell network simulation
│
├── self_healing.py
│   └── Congestion detection and recovery logic
│
├── precoding.py
│   └── Precoding-inspired efficiency estimation
│
├── requirements.txt
│   └── Project dependencies
│
└── .gitignore
    └── Git ignored files and directories
```

### Component Description

| Component              | Responsibility                                                  |
| ---------------------- | --------------------------------------------------------------- |
| `app.py`               | Dashboard, controls, metrics, charts, and visualization         |
| `network_simulator.py` | Simulates cell capacity, user load, utilization, and throughput |
| `self_healing.py`      | Detects congestion and redistributes excess users               |
| `precoding.py`         | Estimates signal efficiency and effective throughput            |

## How Self-Healing Works

The simulation follows a capacity-aware recovery approach:

1. **Network Monitoring:** Collects the current simulated network state for each cell.
2. **Congestion Detection:** Identifies cells where utilization reaches or exceeds 100%.
3. **Neighbor Assessment:** Evaluates available capacity in other cells.
4. **User Redistribution:** Moves excess users from congested cells to neighboring cells with available capacity.
5. **Recovery Evaluation:** Displays updated network conditions and recovery logs.

### Example Simulation

The default scenario begins with the following configuration:

| Cell   | Capacity | Initial Users | Initial Status |
| ------ | -------: | ------------: | -------------- |
| Cell A |      100 |           120 | Congested      |
| Cell B |      100 |            30 | Healthy        |
| Cell C |      100 |            20 | Healthy        |

After the self-healing operation:

| Cell   | Users Before | Users After |
| ------ | -----------: | ----------: |
| Cell A |          120 |         100 |
| Cell B |           30 |          50 |
| Cell C |           20 |          20 |

The simulation redistributes 20 excess users from Cell A to Cell B, bringing Cell A within its configured capacity.

## Precoding-Inspired Efficiency Estimation

The project includes a simplified mathematical model that estimates signal efficiency based on network load.

The estimated efficiency is calculated using a load-dependent interference factor:

[
E = 1 - \min(0.90,\alpha \times L)
]

Where:

- (E) = Estimated signal efficiency
- (\alpha) = Configurable interference factor
- (L) = Ratio of users to cell capacity

Effective throughput is estimated using:

[
T\_{\text{effective}} =
T\_{\text{base}} \times E \times
\min\left(1,\frac{C}{U}\right)
]

Where:

- (T\_{\text{base}}) = Base throughput
- (C) = Cell capacity
- (U) = Number of users

**Note:** This is an illustrative precoding-inspired estimation model, not an implementation of actual Zero-Forcing Per-Group Precoding (ZF-PGP), MIMO signal processing, or a physical-layer 5G simulator.

## Technology Stack

- **Programming Language:** Python
- **Dashboard Framework:** Streamlit
- **Data Processing:** Pandas, NumPy
- **Data Visualization:** Plotly
- **Version Control:** Git and GitHub
- **Deployment:** Streamlit Community Cloud

## Run Locally

Follow these steps to run the project on your local machine.

### 1. Clone the Repository

```bash
git clone https://github.com/RubabShahzadi/5G-SmartHeal.git
```

### 2. Navigate to the Project Directory

```bash
cd 5G-SmartHeal
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

### 4. Activate the Environment

**Windows:**

```bash
venv\Scripts\activate
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

### 6. Run the Application

```bash
streamlit run app.py
```

The application will open in your browser at:

```text
http://localhost:8501
```

## Research Inspiration

This project is inspired by the research paper:

**A Precoding Real-Time Buffer Based Self-Healing Solution for 5G Networks**

The work explores concepts related to real-time network monitoring, congestion detection, neighboring-cell capacity assessment, precoding, and self-healing mechanisms.

5G SmartHeal translates selected high-level concepts into a simplified, interactive software simulation for experimentation and demonstration.

## Current Scope and Limitations

This project is an educational and research-inspired prototype. It does not claim to reproduce the complete methodology or experimental environment of the original research paper.

Current implementation:

- Three-cell simulated network environment.
- Rule-based congestion detection.
- Capacity-aware user redistribution.
- Simplified precoding-inspired efficiency estimation.
- Interactive network monitoring and recovery dashboard.

Not currently implemented:

- Actual 5G hardware or live network integration.
- A continuously updating rolling real-time performance buffer.
- A complete IRP Manager implementation.
- Actual MIMO or ZF-PGP physical-layer signal processing.
- Machine-learning-based predictive congestion detection.

## Future Work

Potential directions for extending the prototype include:

- Implementing a rolling performance buffer for historical network monitoring.
- Developing an IRP-inspired recovery coordination module.
- Exploring machine learning for predictive congestion detection.
- Introducing more realistic network traffic and mobility models.
- Evaluating recovery strategies using additional network performance metrics.
- Extending the simulation to more complex multi-cell scenarios.

## Author

**Rubab Shahzadi**
BS Computer Science | Research & Software Development

- **GitHub:** [https://github.com/RubabShahzadi](https://github.com/RubabShahzadi)
- **Project Repository:** [https://github.com/RubabShahzadi/5G-SmartHeal](https://github.com/RubabShahzadi/5G-SmartHeal)
- **Live Application:** [https://5g-smartheal.streamlit.app/](https://5g-smartheal.streamlit.app/)

---

\<p align="center">
&#x20; \<b>5G SmartHeal — Exploring Intelligent Network Monitoring and Autonomous Recovery\</b>
\</p>
