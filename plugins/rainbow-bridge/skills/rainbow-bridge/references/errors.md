# What a Rainbowbridge error means, and what to do

A tool that cannot do what you asked answers with an error result: a code and a sentence. The sentence is written so you can pass it on to the user. Only a tool that does not exist is a protocol error.

| Code | What happened | What to do next |
| --- | --- | --- |
| `permission_denied` | The owner did not allow this, or it is outside what the session may do | Stop. Tell the user. Ask for a different mode only if the task needs it and the user agrees |
| `session_expired` | The session's time ran out | Ask for a new session with `request_session` if the task is not done |
| `session_paused` | The owner paused you | `wait_for_state` with `active`, or tell the user you are waiting |
| `session_closed` | The session was refused, stopped, or ended | Stop. Tell the user. A new session asks the owner again |
| `stale_request` | The request was outdated or sent twice | Read the window again, then send a new request |
| `target_not_found` | The app, window, or element is gone; or, from `request_session`, the code does not work or the name is not in the list | `list_windows`, then read the window again. From `request_session`: report the lookup failure and ask for a fresh code; no owner decision was received |
| `target_changed` | The window changed after you read it | Read it again, then act on the new reading |
| `background_unavailable` | This cannot be done without the owner's pointer or focus | Try another way first; if there is none, `request_control_mode` with `agent_foreground` |
| `foreground_approval_required` | The step needs the foreground and the owner has not allowed it | `request_control_mode` with `agent_foreground`, and tell the user why |
| `display_unavailable` | The display is missing or changed | `get_screen_size` |
| `capture_unavailable` | The Mac is locked, asleep, showing a screen saver, or macOS has not allowed screen capture | Tell the user; only the owner can fix it |
| `os_permission_missing` | macOS has not allowed Rainbowbridge to send input or read the interface | Tell the user; the owner allows it in System Settings |
| `input_failed` | macOS did not deliver the input | Read the window again; try once more or stop |
| `verification_failed` | The result could not be confirmed | Read the window again and check |
| `connection_lost` | The connection dropped, or Rainbowbridge is not running on this Mac | On this Mac, ask the user to open Rainbowbridge; otherwise wait and try again |
| `rate_limited` | More than 30 calls a second | Slow down |
| `unsupported_platform` | Not supported on this operating system | Stop |

An action result says `dispatched` (sent, not confirmed), `verified` (confirmed), or `failed` with a reason. `dispatched` is not success: read the window to see.
