# Data Format: Real-world Instances

This directory contains real-world instances (`B1` to `B20`).

> **⚠️ Important Note:**
>Any empty or blank cell in the data files **must be treated as 0**.

---

## 1. stops.txt

This file defines the characteristics of all locations (nodes).

| Column | Description |
| :--- | :--- |
| `stopid` | Unique identifier for the stop. |
| `longitude` | Longitude coordinate of the location. |
| `latitude` | Latitude coordinate of the location. |
| `stoptype` | Type of the location:<br>• `0`: Depot<br>• `1`: Customer<br>• `2`: Landfill<br>• `3`: Yard<br>• `4`: Vehicle Start/End Location |
| `currentconttyp` | **Current** container type held at the stop (Relevant only for **Pick-up** customers). |
| `currentcontsize` | **Current** container size held at the stop (Relevant only for **Pick-up** customers). |
| `futureconttyp` | **Requested** container type (Relevant only for **Delivery** customers). |
| `futurecontsize` | **Requested** container size (Relevant only for **Delivery** customers). |
| `materialtype` | • For **Landfill**: Processable waste type.<br>• For **Customer**: Waste type to be disposed of. |
| `servicetype` | Service operation code:<br>`1`: DEL, `2`: FFD, `3`: FDC, `4`: DNR, `5`: DNE, `6`: ER, `7`: BTD, `8`: BDS, `9`: SO, `10`: REL, `15`: DFY, `16`: BFY, `17`: SOY |
| `servicetm` | Service duration required at the stop. |
| `starttm` | Earliest start time for service (Time Window Start). |
| `stoptm` | Latest start time for service (Time Window End). |
| `odid` | **Key ID** used to lookup travel time in the **`od.txt`** file. |
| `priority` | Priority level (Lower value = Higher priority).<br>• **Exception:** `0` for customers means lowest priority; for other stops, `0` means priority is ignored. |
| `ersoflg` | Flexibility flag for ER/SO tasks: `1`: Can accept either ER or SO service; `0`: Ignored. |
| `tandem_capable` | Accessibility for specific vehicles: `1`: Accessible by **two-capacity** vehicles; `0`: Not accessible. |
| `staging_allowed` | Staging permission: `1`: Staging allowed; `0`: Staging not allowed. |

---

## 2. vehicle.txt

This file defines the characteristics of the available vehicle fleet.

| Column | Description |
| :--- | :--- |
| `vehid` | Unique identifier for the vehicle. |
| `starttm` | Shift **start time** (Vehicle can start operation after this time). |
| `endtm` | Shift **end time** (Vehicle must finish operation before this time). |
| `startlocId` | **Stop ID** of the vehicle's designated start location. |
| `lunchduration` | Required duration for the lunch break. |
| `lunchstart` | Earliest possible start time for the lunch break. |
| `lunchend` | Latest possible **completion time** for the lunch break (Lunch must finish by this time). |
| `endlocId` | **Stop ID** of the vehicle's designated end location. |
| `vehcap` | Maximum carrying capacity of the vehicle (number of containers). |
| `containertyp` | Initial inventory on board: `0`: No container; `Non-zero`: Type of the **empty** container currently loaded. |
| `containersize` | Initial inventory on board: `0`: No container; `Non-zero`: Size of the **empty** container currently loaded. |

---

## 3. od.txt

This file serves as the **Origin-Destination Time Matrix**, providing explicit travel times between all valid stops.

| Column | Description |
| :--- | :--- |
| `From` | `odid` of the starting stop. |
| `To` | `odid` of the destination stop. |
| `Time (s)` | **Travel time** between the two stops, in seconds. |

---

## 4. container.txt

This file lists the initial inventory of empty containers available at the Yards.

| Column | Description |
| :--- | :--- |
| `Location` | `yard ID` (The location where the containers are stored). |
| `Container_size` | Size of the stored container. |
| `Container_type` | Type of the stored container. |
| `Available_num` | Initial quantity of available **empty** containers of this size/type. |

---

## 5. params.txt

This file lists global parameters that apply uniformly to all vehicles and operations within the instance.

| Column | Description |
| :--- | :--- |
| `maxroutehrs` | Maximum permitted working hours for a vehicle route (identical for all vehicles). |
| `pretrip` | Required preparation time before a vehicle starts its route (Pre-trip setup time). |
| `posttrip` | Required clean-up time after a vehicle finishes its route (Post-trip close-out time). |
| `staging_srvc_tm` | Time consumed when performing a staging operation. |
| `tandem_time_sec` | Additional time penalty incurred when a two-capacity vehicle visits a stop. |