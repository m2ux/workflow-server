# Inventory comparison

## Active planning records

| Repository | Work items | Entries | Publication |
| --- | ---: | ---: | --- |
| workflow-server | 8 | 122 | [Engineering commit](https://github.com/m2ux/workflow-server/commit/960da90570dd668cfcf829e9dc649f4dc58daefd) |
| prosiform-skills | 28 | 28 | [Engineering commit](https://github.com/m2ux/prosiform-skills/commit/c5961bf7bb5d4b118a65f3960e2e8d33dc2ba4e5) |

The baseline Work Planner reader returned the same ordered inventory for each of these work items as its companion JSON. Each planning README links its inventories. The published cutover removed the opening declarations after the reader landed. All 36 work items start with Overview, preserve their narrative, and read successfully through the merged reader. [workflow-server cutover](https://github.com/m2ux/workflow-server/commit/de7e7196574c42b525e096477d22c4b49566ba24), [prosiform-skills cutover](https://github.com/m2ux/prosiform-skills/commit/75f5ecd8ed4c2bd64d3b48df404689a43a851a63)

Fifteen linked work items on two older open epics have no original declaration. The baseline reader reports no files for those rows. See [Work Package Modes](https://github.com/m2ux/workflow-server/issues/1126) and [Harness Parity](https://github.com/m2ux/workflow-server/issues/1301).

## W07 specimen

The baseline reader returned 25 entries from the [linked W07 work item](https://github.com/shieldedtech/midnight-agent-eng/blob/engineering/artifacts/planning/2026-11-20-321-i02-e18-w07-slice-authoring-conformance/w07.md). The extracted JSON contains all 25 in the same order. The extracted Markdown starts with Overview. Its narrative bytes match the source after the opening inventory and separating blank line.

Both ordered lists produce SHA-256 `e64504dc6917aa91cec7854cc2cadc58384bf314bf685e94fae0270b87a44cf7` when encoded as a compact JSON array. The comparison used a local copy of the private planning record.
