# Table-Agent-Assisant

[简体中文](README.zh-CN.md) · [Hub files](hardware/hub/) · [3D models](mechanical/k151-m5stack/) · [Credits and references](docs/credits.md)

A tabletop robot project based on the M5Stack StackChan K151. The lower dock is designed to connect the robot to a PC for wired communication and firmware updates, supply charging power, and provide USB peripheral ports. The repository contains Hub design checkpoints and the documented plan for integrating them with the K151.

## Hub PCB layout

![Saved top view of the 76 × 46 mm B+ PCB layout checkpoint](hardware/hub/pcb-layout-76x46.png)

The pictured B+ checkpoint extends the upper edge for USB7. USB6 sits on the right edge, U10 sits between the two upstream connectors and U2, and U11 sits toward the upper left of that group. The four mounting holes form a 70 × 36 mm rectangle. The four-layer routing plan uses L1 for connector escape and high-speed pairs, L2 for ground reference, L3 for power and local ground, and L4 for existing underside parts and lower-speed signals. Final impedance, return paths and enclosure clearances are still open.

- **PCB checkpoint** · Open Board1 → PCB1 in EasyEDA Pro. The saved USB7 CC readback reported 837 DRC items across the board and zero in the checked local scope. [Editable PCB project](hardware/hub/board1-usb7-cc.epro2) · [Readback](hardware/hub/board1-usb7-cc-readback.json)
- **Single-sheet schematic** · A separate December 3 snapshot for reading the circuit. ERC recorded one U1 attribute warning. [Schematic preview](hardware/hub/board1-schematic.png) · [Editable schematic project](hardware/hub/board1-single-sheet.epro2) · [ERC](hardware/hub/board1-schematic-erc.json)

[Board1 archive thumbnail and Hub file index](hardware/hub/README.md)

## 3D models and fit

- **Hub** · Earlier 42 mm board assembly STEP for checking connector position, component height and initial packaging. Open in a CAD viewer. Final enclosure, mounting and fit checks have a place in the fit report. [Download STEP](hardware/hub/hub-42mm-draft.step) · [Fit report](mechanical/fit_report.md)
- **K151** · Ten unmodified M5Stack STL files for the base, main shell, bearing support, light guides and servo assembly. [Browse and preview models](mechanical/k151-m5stack/) · [Part index and license](mechanical/k151-m5stack/README.md)

## Functions and reuse

| Module | Function and implementation status | Reuse and next work |
| --- | --- | --- |
| Hub upstream and USB fan-out | B+ hardware checkpoints cover the VL812 Hub and the USB6/USB7 front end. The Rev D target has four external USB-A ports and an internal Core USB path. | Recheck connector escape, ESD and CC before reuse. Complete high-speed routing, isolation topology and enumeration checks. |
| Dock power and update | Planned PC power, optional auxiliary power up to 20 W, and wired USB CDC to Core. Charging control and firmware update flow remain integration work. | Reuse the power budget and policy prototype. Check backfeed, current limits and charging temperature before connecting the battery. [Power budget](docs/power_budget.md) · [Policy prototype](firmware/rev-d/power_policy.hpp) |
| K151 Core | The factory Core provides control, display, audio and sensing. Display, camera and ToF changes are proposed. | Reuse the factory HAL and documented interfaces. Confirm panel pinout, camera FPC and optical clearance before selecting parts. [Factory board matrix](docs/factory_baseline.md) |
| Body | Retain the Adapter, Ring and Touch functions and the body structure. The Power board and servo power changes are proposed. | Use the factory boards as the reference for connectors, NFC, lighting and touch. Check battery and servo limits. [Board change register](docs/pcb_change_register.csv) |
| Structure and materials | The dock is planned as a removable assembly at the stationary base. Material choices and tolerances remain open. | Use the M5Stack models to check mount points, cable bend space and servo motion. Record choices and samples in the fit report and BOM. [Fit report](mechanical/fit_report.md) · [Cost sheet](bom/cost.csv) |

## Further work and references

[Rev D requirements](docs/requirements.md) · [Decisions](docs/decision_log.md) · [Open verification](docs/blockers.md) · [Source manifest](docs/source_manifest.csv) · [Credits and references](docs/credits.md)
