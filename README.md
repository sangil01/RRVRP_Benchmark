# Roll-on Roll-off Vehicle Routing Problem

## Introduction
The Roll-on Roll-off Vehicle Routing Problem (RRVRP) is a vehicle routing problem that addresses waste collection and disposal using container units. This repository contains the **datasets** and **computational results** for the RRVRP as proposed in the paper “*Pattern-based Adaptive Large Neighborhood Search Algorithm for the Roll-on Roll-off Vehicle Routing Problem*”. Detailed descriptions of the file formats are provided in the README file within each directory.

## Repository Structure and Guide

This repository is organized to clearly separate **datasets** from **computational results**, ensuring clarity and ease of navigation for replication.

---

### 📁 RRVRP_datasets/

This directory contains all the Roll-on Roll-off Vehicle Routing Problem (RRVRP) instances used in the experimental analysis.

* **:card_index_dividers: `data_MILP/`**
    * **Contents:** Synthetic instances (A1 to A15).
    * **Format Note:** Please refer to the dedicated `README.md` within the [`📁data_MILP`](https://github.com/sangil01/RRVRP_Benchmark/tree/main/RRVRP_datasets/data_MILP) folder for details on the instance file format.

* **:card_index_dividers: `data_Real/`**
    * **Contents:** Real-world instances (B1 to B20). 
    * **Format Note:** Please refer to the dedicated `README.md` within the [`📁data_Real`](https://github.com/sangil01/RRVRP_Benchmark/tree/main/RRVRP_datasets/data_Real) folder for details on the instance file format.

---

### 📁 RRVRP_results/

This directory contains all output files and logs generated from the computational experiments. Please refer to the dedicated `README.md` within the [`📁RRVRP_results`](https://github.com/sangil01/RRVRP_Benchmark/tree/main/RRVRP_results) folder for details on the output file format.

* **📁: `results_Real/`**
    * **Contents:** Results for the real-world instances (`data_Real`).
        * `results_Construction_subsetOperator_oneTrip`: Results from the construction algorithm with single trips and basic operators.
        * `results_ALNS_subsetOperator_oneTrip/`: Results from ALNS with single trips and basic operators.
        * `results_ALNS_oneTrip/`: Results from ALNS with single trips and all operators.
        * `results_ALNS_twoTrip_Staging/`: Results from ALNS with all trips and all operators, considerting staging.
        * `results_ALNS_twoTrip_noStaging/`: Results from ALNS with all trips and all operators, without staging.
        * `results_ALNS_twoTrip_BestTripSelect/`: Results from ALNS with all trips, all destroy/repair operators, using the greedy trip selection operator.
        * `results_ALNS_twoTrip_RandomTripSelect/`: Results from ALNS with all trips, all destroy/repair operators, using the random trip selection operator.
        * `results_ALNS_twoTrip_Roulette-wheelTripSelect/`: Results from ALNS with all trips, all destroy/repair operators, using the roulette-wheel trip selection operator.

* **📁: `results_MILP/`**
    * **Contents:** Results for the small-scale instances (`data_MILP`).

* **📁: `results_Benchmark/`**
    * **Contents:** Comparative results against the benchmark instances as proposed by [**Wy et al. (2013)**](https://www.sciencedirect.com/science/article/pii/S0377221712006649).

---

## 💻 Code and Executables

The PALNS implementation relies on a proprietary optimization engine provided by the company and therefore cannot be released as open-source code. Executable files may be provided upon reasonable request, subject to applicable redistribution restrictions. Please contact the corresponding author for further information.

---

## :email: Contact

If you have any questions or require further information regarding this repository, please feel free to contact the authors:

* **Sangil Han** – hansangil01@postech.ac.kr
* **Seungyeop Lee** – sylee1509@postech.ac.kr
* **Byung-In Kim** – bkim@postech.ac.kr
