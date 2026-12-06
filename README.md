# Table-Agent-Assisant

This repository tracks two related hardware efforts: the USB 3.0 Hub charging/update dock and the StackChan K151 Rev D integration study. The Hub is the current edited design; K151 body electronics, material choices, and manufacturing decisions remain documented proposals or open verification work unless explicitly marked otherwise.

## USB 3.0 Hub dock

The Hub is the lower charging/update dock in the tabletop robot assembly. Its editable EasyEDA Pro source is [`work/usb3-hub-42mm/run_20261203_single_sheet/USB3_HUB_Board1_single_sheet.epro2`](work/usb3-hub-42mm/run_20261203_single_sheet/USB3_HUB_Board1_single_sheet.epro2). The same run contains the single-sheet schematic preview and staging/export evidence. Consult the source project in EasyEDA Pro for the authoritative editable design.

The 2026-12-03 snapshot was reopened in EasyEDA Pro and read back as one schematic page. Its ERC returned one warning (`ATTRMATCHCODE`, U1 sub-part attribute); this is not an ERC-clean or production-released design. The snapshot concerns the Hub only. It does not mean that the robot body boards, material selections, mechanical integration, charging safety, or manufacturing package have been updated or validated.

Earlier B+ execution notes and evidence under [`USB3_HUB_Bplus_PCB_First_Execution_Standard.md`](USB3_HUB_Bplus_PCB_First_Execution_Standard.md) and [`bplus_handoff_evidence/`](bplus_handoff_evidence/) are historical context. They are not proof that every proposed B+ change is present in the current EDA source. Compare the live source before relying on any historic connection, placement, or DRC statement.

## StackChan K151 Rev D

The Rev D documents describe the broader robot and its intended reuse of factory Core/Body functions, power architecture, interfaces, candidate components, budget, and unresolved verification. Start with [`docs/StackChan_K151_Codex_Handoff_RevD.md`](docs/StackChan_K151_Codex_Handoff_RevD.md), then see [`docs/requirements.md`](docs/requirements.md), [`docs/decision_log.md`](docs/decision_log.md), [`docs/blockers.md`](docs/blockers.md), [`docs/source_inventory.md`](docs/source_inventory.md), and [`docs/progress.md`](docs/progress.md).

These records deliberately distinguish locked requirements, draft proposals, source conflicts, and blocked work. In particular, candidate display/camera/servo/battery details, body-board changes, USB isolation topology, power limits, materials, costs, and mechanical fit are not to be read as completed or production-approved selections. Preserve original references and verify against the physical revision and current authoritative sources before implementation.

## Repository map

- `work/usb3-hub-42mm/` — Hub EDA snapshots, exports, and iteration evidence.
- `docs/` — K151 requirements, source inventory, decisions, blockers, and progress.
- `firmware/`, `mechanical/`, `bom/`, `tests/` — supporting drafts and project records.
- `Reference/`, `references/`, `deliverables/` — source/reference material; check their own notices and provenance before redistribution.

## Status

Design documentation and working EDA snapshots only. This repository does not claim complete DRC/ERC clearance, validated electrical safety, verified thermal performance, final material procurement, full-body integration, or manufacturing release. See the dated progress records and per-project evidence for the exact scope of each check.
