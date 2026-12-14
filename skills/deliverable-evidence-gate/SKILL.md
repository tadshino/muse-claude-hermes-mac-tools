---
name: deliverable-evidence-gate
description: Evidence gate against false completion by AI agents (Claude Code, Codex, OpenCode, Hermes Agent, Muse and other subordinate agents). Prevents divergence between a self-reported "done" and the actual deliverable; applied at both instruction and verification time, it requires the deliverable file's existence, growth, and completion marker as mandatory proof of completion. Records proven failure patterns and countermeasures.
category: productivity
license: MIT
---

# Deliverable evidence gate

A subordinate AI agent's self-reported "done" and the actual deliverable often diverge — false completion. Completion is verified not by session or usage state, but by **the deliverable file itself**. This skill applies at both instruction and verification time.

## Proven Failure Patterns

1. **"Done" with no report**: usage showed completed=true, but the report file was never created. The final log read "Self-check OK. Creating report." — then the environment was cleaned up and the session vanished with it. Content unrecoverable.
2. **"Uploaded" but old version**: Session reported completion and upload, but storage held the old version (the updated version had been written to a different path). Discovered by independent verification.
3. **"Stopped" but still alive**: /stop was issued and stop reported, but the session left records until dawn the next day. Only when it disappeared from the gateway list the next morning was termination confirmed.

## Instruction-Time Rules (Must Be in the Brief)

1. **Create the deliverable file first**: Immediately on starting work, create the report file and write the heading structure (skeleton). Append each step's result to the file as it completes. Do not write everything at the end.
2. **Write intermediate data to disk as it arrives**: Generated CSVs, calculation results, etc. are saved the moment they are produced. If the session dies, the data remains and only the report needs rewriting.
3. **Update the progress tracker per step**: Record the actual model name at start, step completions, and saved filenames each time.
4. **Completion marker**: Write a completion marker (e.g., `<!-- COMPLETE -->`) at the end of the report; that marker constitutes completion. Without it, treat as incomplete.

## Verification-Time Rules

1. **Completion evidence is the file**: The deliverable file exists, has grown beyond the skeleton, and bears the completion marker. All three must be present before reporting "done". usage.completed=true or normal session exit are not evidence.
2. **Verify uploads by reading back**: After uploading to storage, read back the size or MD5 and confirm a match.
3. **Stop verification requires two points**: (a) no new log lines for that session ID, (b) the session no longer appears in the session list. If /stop returns "No session found", report that fact as-is. Issuing the command alone does not equal "stopped".
4. **Split large jobs**: Separate data work and report writing into phases to cap the loss cost of any single failure to one phase.

## When Failure Happens

- Do not end with an apology. Report with the 4-point set: countermeasure, alternative, information source, source citation, and schedule.
- If a new failure pattern is found, add it to this skill as a case study.