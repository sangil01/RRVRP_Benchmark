# Data Format: MILP Instances

This directory contains synthetic instances (`A1` to `A15`).

> **⚠️ Important Assumption**
>
> In these datasets, the **travel time** between two stops is assumed to be identical to the **Euclidean distance** between their coordinates. Any blank cell in the data files **must be processed as 0.**


---

## 1. stops.txt

This file defines the characteristics of all locations (nodes) involved in the routing problem.

| Column | Description |
| :--- | :--- |
| `stopid` | Unique identifier for the stop. |
| `X` | X coordinate of the location. |
| `Y` | Y coordinate of the location. |
| `stoptype` | Type of the location:<br>• `0`: Depot<br>• `1`: Customer<br>• `2`: Landfill<br>• `3`: Yard<br>• `4`: Vehicle Start/End Location |
| `currentconttyp` | Current container type held at the stop (Relevant only for **Pick-up** customers). |
| `currentcontsize` | Current container size held at the stop (Relevant only for **Pick-up** customers). |
| `futureconttyp` | Requested container type (Relevant only for **Delivery** customers). |
| `futurecontsize` | Requested container size (Relevant only for **Delivery** customers). |
| `materialtype` | • For **Landfill**: Processable waste type.<br>• For **Customer**: Waste type to be disposed of. |
| `servicetype` | Service operation code:<br>`1`: DEL, `2`: FFD, `3`: FDC, `4`: DNR, `5`: DNE, `6`: ER, `7`: BTD, `8`: BDS, `9`: SO, `10`: REL, `15`: DFY, `16`: BFY, `17`: SOY |
| `servicetm` | Service duration required at the stop. |
| `starttm` | Earliest start time for service (Time Window Start). |
| `stoptm` | Latest start time for service (Time Window End). |
| `priority` | Priority level (Lower value = Higher priority).<br>• **Exception:** `0` for customers means lowest priority; for other stops, `0` means priority is ignored. |
| `ersoflg` | Flexibility flag for ER/SO services:<br>• `1`: Can accept either ER or SO service.<br>• `0`: Ignored. |
| `tandem_capable` | Accessibility for specific vehicles:<br>• `1`: Accessible by **two-capacity** vehicles.<br>• `0`: Not accessible. |
| `staging_allowed` | Staging permission:<br>• `1`: Staging allowed.<br>• `0`: Staging not allowed. |

---

## 2. vehicle.txt

This file defines the characteristics of the available vehicle fleet.

| Column | Description |
| :--- | :--- |
| `vehid` | Unique identifier for the vehicle. |
| `starttm` | Shift **start time** (Vehicle can start operation after this time). |
| `endtm` | Shift **end time** (Vehicle must finish operation before this time). |
| `lunchduration` | Required duration for the lunch break. |
| `lunchstart` | Earliest possible start time for the lunch break. |
| `lunchend` | Latest possible **completion time** for the lunch break (Lunch must finish by this time). |
| `vehcap` | Maximum carrying capacity of the vehicle (1 or 2). |
| `containertyp` | Initial inventory on board:<br>• `0`: No container.<br>• `Non-zero`: Type of the **empty** container currently loaded. |
| `containersize` | Initial inventory on board:<br>• `0`: No container.<br>• `Non-zero`: Size of the **empty** container currently loaded. |

## 3. od.txt

This file serves as the **Origin-Destination Time Matrix**, providing explicit travel times between all valid stops.

| Column | Description |
| :--- | :--- |
| `From` | `stopid` of the starting stop. |
| `To` | `stopid` of the destination stop. |
| `Time (s)` | **Travel time** between the two stops, in seconds. |

---