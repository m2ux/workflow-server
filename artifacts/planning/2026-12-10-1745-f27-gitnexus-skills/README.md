# F27: GitNexus Skills User Managed, Outside the Workspace — December 2026

> Hot-fix record · Created 2026-12-10

## Executive Summary

The workspace tracks no GitNexus skills and ignores `skills/gitnexus`. Each user links that path to their GitNexus checkout's `gitnexus-claude-plugin/skills`, or keeps a copy for their version, and it stays untracked. The README's layout names the path; the settings template's GitNexus skill permissions stay.

Before this fix the workspace carried six GitNexus skills copied from an earlier release. Against GitNexus 1.6.13-rc.260 each differed and six newer skills were missing, and a user who linked the path to their own checkout saw the tracked files deleted and the link untracked.

## Review

Two review cycles ran on the delivering pull request, each by an independent read-only agent. The first found three nonblocking gaps: no word on where the skills now come from, no notice that a checkout's unmodified tracked copy goes at its next merge, and a test that covered a link but not a folder; each was fixed. The second, gated on blocking defects, found none. Both are in the [agent review record](agent-review.json).

## Validation

[Validation](validation.md) at `3a7e80306ff4895424d1c3d8a8dacd1060121486`. The pull request merged as `58e8c1e125f8cd2b1ea988d7ccf9095a955151c0`.
