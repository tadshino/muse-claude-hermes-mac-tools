---
name: line-mac-posting
description: Post a message to LINE for Mac remotely over SSH plus a GUI-session helper, avoiding the minimized-window, clipboard-encoding and send-key traps.
license: MIT
---

# LINE for Mac posting from Claude (SSH + GUI-session agent)

Post a message to a chat in LINE for Mac on an Apple-silicon Mac, driven remotely
over SSH plus a GUI-session helper. Proven end-to-end in the author's own
environment. The companion kit (driver `line_post.sh` and helpers) is planned
for a follow-up release of this repository under `line-posting/`.

## Preconditions (to be granted by the Mac's owner)

- System Settings → Privacy & Security → Accessibility: `sshd-keygen-wrapper` ON
  (lets System Events UI scripting work over SSH).
- The `cgclick` binary has "device control and data access" allowed.
- A way to screenshot the Mac's screen is available (verification).
- LINE is signed in on the Mac.

## The three traps that made this look impossible (do not rediscover them)

1. **Minimized windows.** If LINE's window is minimized into the Dock, clicks go
   nowhere, `activate` does NOT restore it, and window captures still render the
   (stale) surface, so everything *looks* fine. Always un-minimize first by
   AX-clicking the Dock icon (`dock_unminimize.applescript`). If input seems
   blocked, check minimization before blaming permissions.
2. **pbcopy garbles Japanese.** Under the SSH session's locale, `pbcopy` decodes
   UTF-8 input with a legacy encoding; the posted text comes out as mojibake while
   URLs survive, and a `pbpaste` byte round-trip still falsely "verifies". Set the
   clipboard ONLY via `set_clipboard.applescript` (explicit `«class utf8»`) and
   verify by the script's string read-back `cmp` (CLIPBOARD_UTF8_OK).
3. **Send key is Cmd+Enter** in this LINE configuration. Plain Return / key code 36
   does not send. Paste and send both work as System Events `keystroke` over SSH
   once the window is visible and frontmost. (The recompiled cgclick's *keyboard*
   events were ineffective; its *mouse clicks* work. Use cgclick for clicks only.)

## Procedure

1. Write the exact message to a UTF-8 file. Get the owner's approval of the text and the
   target chat, as for any external message.
2. Screenshot LINE and find the target chat's row in the chat list. With the window
   normalized to (16,94)+1249x701, row centers are at screen x=328, y ≈ 240 for
   row 1, +92 per row (row 2 ≈ 332, row 3 ≈ 424).
3. Run the driver **without** `--send`:
   `line-posting/line_post.sh <message_file> --chat-row <Y>`  (kit planned for a follow-up release)
   It pushes the kit to `~/bin/line-post/` on the Mac, installs the temporary
   cgclick LaunchAgent, normalizes the window, un-minimizes it, clicks the row,
   sets + verifies the clipboard, and pastes into the input.
   (A `--search <query>` mode exists but is EXPERIMENTAL: the search-field click
   does not reliably take keyboard focus, and the typed query can land in the
   message input instead — dry-run v1 failed exactly this way. Prefer --chat-row.)
4. **Verify before sending** (mandatory): screenshot of the Mac's screen — check (a) the header is the intended chat, (b) the input field
   shows the full message with correct Japanese (the AX textarea value in the snap
   result shows it too).
5. Send: re-run is unnecessary — send directly (note the activate + 2s delay;
   keystroke scripts without them are flaky):
   `ssh … 'osascript -e "tell application \"LINE\" to activate" -e "delay 2" -e "tell application \"System Events\" to keystroke return using command down"'`
   (or run the driver with `--send` from the start only when the target chat is
   already open and verified).
6. Verify the sent bubble by screenshot (clean Japanese, correct chat, timestamp).
7. Teardown the agent: `line_post.sh --teardown` (the driver does this automatically
   unless `--keep-agent`). Helper files under `~/bin/line-post/` and `/tmp` may stay.

## Clearing a draft from the input

Cmd+A does NOT select-all in this LINE's input (verified). Clear by sending
`key code 51` (Delete) repeatedly — one character per event, with ~0.3s delays,
N+4 times for an N-character draft (AppleScript `repeat` loop works).

## Click map (normalized window 1249x701 at (16,94); capture 1280x718)

- Chat rows: screen x=328; row 1 center y≈240, each further row +92.
- Search field: screen (328, 192) — click focus unreliable, see --search warning.
- Message input area: (943, 704).

## Failure notes

- LINE's AX tree is custom-drawn; accessibility inspection sees only ~5 elements (window,
  buttons, search field, textarea). The textarea *value* is readable — that is the
  reliable paste verification. `screencapture` does not work over SSH; use a GUI-session screenshot method.
- Unsend （送信取消） of a sent message could not be driven reliably (right-click
  menus did not open via synthetic input). If a post must be withdrawn, ask the owner to
  long-press → 送信取消 on his phone.
- LINE's local data folder is TCC-blocked over SSH; this method never needs it.
