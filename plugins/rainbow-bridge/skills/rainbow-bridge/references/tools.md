# Rainbowbridge tools

Every tool but the first three needs a session the owner allowed. The tools for observing and acting are the Computer Use driver's own, all of them: the lists below name the ones used most, of the driver Rainbowbridge carries today, and each tool's own description is the authority on its arguments. What a call may do follows from what the owner chose for the session: a call that needs more, such as their pointer, a file written on their Mac, their clipboard, their browser, or a script, is refused until they allow it. Window tools take the `pid` and `window_id` from `list_windows`. Action tools take an optional `delivery_mode`, `background` unless said otherwise.

In Codex, the plugin starts with session and desktop tools. If you need browser or clipboard tools, call `choose_tools` with the corresponding `group`. Choose `inspect` for screen inspection and diagnostics, `other` for advanced actions or `all` for a client that can display the full catalog. The same session and permissions apply. If the client keeps its old list after a change, report that limitation. A direct stdio registration with the desired tools can be used in another session.

## The computer and the session

| Tool | What it does |
| --- | --- |
| `list_computers` | This Mac, and the other computers in its list, each with its name, the state of the session with it, and whether it lets this Mac in without asking |
| `get_computer` | One computer from that list, and the session with it |
| `request_session` | Asks the owner for the session now and returns once they decide. With `code` (the six digits another computer shows) or `name` (from `list_computers`), and `purpose`, it is for that computer, and the tools then operate it. `mode` names how you would work: `only_look`, `ask_first` (the default), `work_in_the_background`, or `do_anything` |
| `get_session` | What the session may do, its mode, the apps it is limited to, and the time left |
| `wait_for_state` | Waits for a state, for example `active` after a pause (`state`, optional `timeout_seconds`) |
| `request_control_mode` | Asks the owner for `agent_foreground` (their pointer and focus) or gives it up with `agent_background` (`mode`) |
| `release_control` | Gives the pointer and focus back and goes on in the background |
| `get_action_result` | The result of an earlier action by its `action_id` |
| `close_session` | Ends the session for good |

## Observing

| Tool | What it does |
| --- | --- |
| `list_windows` | The windows of one process (`pid`) or of the whole desktop, with `pid` and `window_id`. Start here |
| `get_window_state` | One window's interface tree as text and a screenshot, each element with its `element_token`. Read again after acting; `include_screenshot: false` is cheaper when text is enough |
| `get_desktop_state` | A picture of the whole main display, to see what is where. To act, read the window |
| `list_apps` | Applications on the Mac, running or not, with the `bundle_id` `launch_app` takes |
| `get_screen_size` | The main display's size and scale |
| `zoom` | A closer picture of part of a window, for small text |
| `verify_state` | Checks that a window or an element is as you expect, waiting a moment if it has to |
| `get_guide` | The driver's own guide, by `topic` |

## Acting

| Tool | What it does |
| --- | --- |
| `launch_app` | Starts an app by `bundle_id` without bringing it to the front, and answers with its `pid` and its windows |
| `click` | Presses an element from the last reading of that window (`element_token`), with no point and no pointer: prefer it. Or clicks at `x`, `y`, pixels in that window's screenshot |
| `type_text` | Types `text` into the element you name, or into the focused text field |
| `press_key` | Presses one `key`: `return`, `escape`, `tab`, an arrow |
| `hotkey` | Presses `keys` together, for example `["cmd", "c"]` |
| `scroll` | Scrolls in a `direction`, by lines or by pages |
| `move_cursor` | Moves your own cursor over `x`, `y` of a window without clicking, to hover |
| `drag` | Presses at `from_x`, `from_y`, moves to `to_x`, `to_y`, releases |
| `bring_to_front` | Brings a window to the front. Takes the owner's focus, so it needs the foreground |
| `double_click`, `right_click` | As `click`, twice or with the other button |
| `set_value` | Sets a field, a slider, or a pop-up button to `value` in one step, and reads it back |
| `invoke_menu` | Runs a menu item by its `path`. In the application in front it takes the owner's focus, so there it needs the foreground |
| `run_steps` | Several actions in one call, in order, stopping at the first that fails, with a reading of the window afterwards if you ask for one (`observe`) |

## What the owner has to have allowed

The clipboard (`clipboard_read`, `clipboard_write`), pages of the owner's browser (`page`, the `browser_` tools), a script (`run_script`), recording, a file written on the Mac (`screenshot_out_file`), and an application started with arguments or from a path are each allowed, asked about, or refused by what the owner chose. A refusal is `permission_denied`, or `foreground_approval_required` for the pointer: say what you need and why, and do not try another way around it.
