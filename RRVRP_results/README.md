# Experimental Results Format

This directory contains the computational results for the RRVRP experiments. The results are provided in two formats: a summary text file and a detailed CSV solution file for each instance.

> **⚠️ Important Note regarding CSV Files**
>
> The CSV files are generated based on a specific corporate dataframe structure. **Please ignore any columns that are not explicitly defined in the table below**, as they are not relevant to the interpretation of the experimental results.

---

## 1. Summary File (`.txt`)

This file (`[Instance Name].txt`) provides high-level metrics of the solution found by the algorithm.

| Item | Description |
| :--- | :--- |
| **All time** | Total computational time of the algorithm. |
| **route time** | Total travel time of the solution found. |
| **vehicle num** | Number of vehicles used in the solution. |

---

## 2. Detailed Solution File (`.csv`)

This file (`[Instance Name].csv`) contains the detailed route sequence and state information for each vehicle.

### Vehicle & Stop Information
| Column | Description |
| :--- | :--- |
| `ROUTE_ID`| Identifier for the specific route, represented by the assigned vehicle's ID. |
| `VEHICLE_ID` | Identifier of the vehicle performing the route. |
| `TOTAL_STOPS` | Total number of customers served by this vehicle. |
| `TOTAL_SECS` | Total working duration of the vehicle (in seconds). |
| `Origin ID` | Customer ID associated with the `Actual ID`. |
| `Actual ID` | ID of the stop actually visited. |
| `Stop Type` | Type of the location:<br>• `0`: Depot<br>• `1`: Customer<br>• `2`: Landfill<br>• `3`: Yard<br>• `4`: Vehicle Start/End Location |
| `Material Type` | Waste type for the stops corresponding to the `Origin ID`. |
| `ServiceType` | Service code for the stops corresponding to the `Origin ID`.<br>*(Note: Stops capable of flexible ER/SO service are recorded as `15`)*. |
| `Priority` | Priority level of the stops corresponding to the `Origin ID`. |

### Cargo Information
*State of the vehicle **immediately before** visiting the current stop.*

| Column | Description |
| :--- | :--- |
| `Current Type` | Type of the **1st container** on board. |
| `Current Size` | Size of the **1st container** on board. |
| `Current Type2` | Type of the **2nd container** on board. |
| `Current Size2` | Size of the **2nd container** on board. |
| `EmptyContainer` | Number of **empty** containers on board. |
| `FullContainer` | Number of **full** containers on board. |

### Staging Information
*Relevant only when staging operations or retrievals occur.*

| Column | Description |
| :--- | :--- |
| `Staging ID` | Customer ID related to the container being staged or retrieved. |
| `Staging Current Type` | Type of the **1st container** being staged or retrieved. |
| `Staging Current Size` | Size of the **1st container** being staged or retrieved. |
| `Staging Current Type2` | Type of the **2nd container** being staged or retrieved (Exists because staging can occur simultaneously with retrieval). |
| `Staging Current Size2` | Size of the **2nd container** being staged or retrieved (Exists because staging can occur simultaneously with retrieval). |

### Time & Schedule Information
| Column | Description |
| :--- | :--- |
| `Travel Time` | Travel time required to reach this stop from the previous one. |
| `Arrival Time` | Time when the vehicle arrives at the stop. |
| `Wait Time` | Waiting duration if the vehicle arrives before the `Start Time`. |
| `Service Time` | Duration of service operation at the stop. |
| `Depart Time` | Time when the vehicle departs for the next stop. |
| `Start Time` | Earliest start time for service (Time Window Start). |
| `End Time` | Latest start time for service (Time Window End). |
| `ER-SO FLAG` | Indicator for the actual service performed (for flexible tasks):<br>• `0`: Serviced as **ER** <br>• `1`: Serviced as **SO**|