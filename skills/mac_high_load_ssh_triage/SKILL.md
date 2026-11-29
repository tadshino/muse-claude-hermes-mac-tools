---
name: mac-high-load-ssh-triage
description: Diagnose a load-induced SSH drop on a Mac, tell load apart from a real outage, spot a stalled Hermes session, and defer heavy local work until the load calms.
license: MIT
---

# Work with the Mac when load is high

## Tell load apart from a down Mac

- Treat a closed SSH connection as a load symptom first when the Mac was reachable moments before and the load was high.

- Check the load with a short SSH command before you declare the Mac down, and record the load average and the top CPU process with the result.

- Treat mediaanalysisd above 200 percent CPU as the known cause, because its Photos library reanalysis backlog drives load to 25 and above and drops SSH connections while the Mac stays up.

- Do not send a down warning on one closed connection, because a watchdog alarm at load 51 turned out to be a false alarm in the author's environment and the Mac had never gone down.

- Remember that lid sleep can be an outage cause (the author's fix was `pmset disablesleep 1`), so check sleep only when the Mac is unreachable for a sustained period and the load check cannot run.

## Retry a dropped SSH connection

- Retry a closed SSH connection at least twice with a short wait between tries before you mark the job failed.

- Use the proxy SSH route with IdentitiesOnly and accept-new host key handling, because without IdentitiesOnly authentication fails with too many authentication failures.

- Run the retry from a fresh shell when the first connection closed mid command, and treat a second clean connection as proof the Mac is up even if the first job step must run again.

- Report the load, the retry count and the outcome in the job result, so a later run can tell a load drop from a real outage.

## Spot and recover a stalled Hermes session

- Require a progress file before you dispatch a long Hermes job on the Mac, and have the job update the file with its output count and last progress time at regular intervals, so a silent job is visible instead of looking busy.

- Check for a Hermes session already running the same job before you dispatch a new one, and do not start a second session while the first is still alive, because two parallel sessions can stall together and hide each other.

- Judge a session by CPU time and output growth rather than by wall time alone, and treat a session as stalled when its CPU time stays near zero while its output stops growing, as in a session alive for hours with only seconds of CPU time.

- Treat repeated Gemini stream disconnects followed by a fall back to the local Qwen 9B model as a provider failure rather than normal slowness, because that fall back can run at about 5 to 15 minutes per response while the job's output stops growing.

- Report the stall to the owner with the elapsed time, the CPU time and the last output growth, and ask whether to stop and rerun with a different model or provider or to watch and wait, because stopping a Mac process needs the owner's approval and a rerun on the same failing route repeats the stall.

- Switch the model or provider on the rerun instead of repeating the same route, using the paid Gemini route in the hermes_paid_gemini_cdp skill or a reordered free model chain, and record whether the switch worked so a second stall is reported rather than looped.

- Resume a job from its saved cache or progress file after a Mac restart instead of starting the fetch again, because a job's cache can survive a restart intact and resume growing.

## Throttle the photo analysis load

- Check whether the throttle watcher is running before you try a heavier fix, because the watcher applies renice plus 20 and taskpolicy minus b to mediaanalysisd and photoanalysisd every 60 seconds.

- Verify the throttle by reading the process nice value and confirming mediaanalysisd has dropped out of the top CPU consumers, and read the throttle log when the nice value is not 20.

- Never stop a Mac process on your own, because the owner requires verification and a report plus their approval before any process is stopped.

- Do not rely on kill or on launchctl disable for mediaanalysisd, because it ignores SIGTERM and a kill with signal 9 respawns it near 190 percent CPU while the disable does not hold it down.

## Defer heavy local work until calm

- Defer a heavy Hermes turn that uses the local 14B model until the Mac is calm, because its session prefill needs about 7 minutes at 35 tokens per second under load and the gateway waits only about 5 minutes.

- Treat the Mac as calm only after two consecutive checks show load5 below 8 and mediaanalysisd below 50 percent CPU.

- Use the cloud free model routing for ordinary Hermes work while the Mac is loaded, and keep the local model for single heavy tasks once the load has calmed.

## Related

- Tailscale is a convenient way to reach the Mac remotely over SSH.

## Alternatives for better results

- Wait for the photo analysis backlog to finish instead of forcing work through it, because its spikes subside when the backlog finishes.

- Split a long Mac job into a short load check and a later main run, so the main run starts only when the load check shows calm conditions.

- Keep the throttle watcher and the load retest hook in place rather than adding a second throttle, because a second watcher would fight the first one for the same processes.

- Switch the provider on a rerun instead of waiting longer on a stalled route, because a route that disconnects twice rarely recovers on its own.
