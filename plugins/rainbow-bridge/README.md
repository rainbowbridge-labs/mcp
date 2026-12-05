# Rainbowbridge for Codex

Use Codex on an Apple silicon Mac to operate another Mac with its owner's permission. The plugin includes the MCP server and its transport library. The Mac you want to operate runs the Rainbowbridge app.

## Install on the Mac running Codex

1. In Codex, open **Settings → Plugins → Add → Add plugin marketplace**.
2. Enter `rainbowbridge-labs/mcp` in **Source**. Leave Git ref and Sparse paths empty and choose **Add marketplace**.
3. Open **Browse directory**, select the **Rainbowbridge** marketplace, and install **Rainbowbridge**. If you already installed a local alpha, disable the old copy and select this Git source.
4. Start a new **local** Codex chat on the MacBook. Ask the Rainbowbridge plugin to call `list_computers`. A new installation can reach a Mac that is not yet listed by using its sharing code.

## Try a task on the Mac mini

Open Rainbowbridge on the Mac mini, enable Accessibility and Screen Recording when requested, and choose **Share this Mac**. In the MacBook chat, give the plugin the six-digit code and ask it to calculate 17 × 23 in Calculator on that Mac, read the displayed result, then close the session. In the Mac mini's approval window, check the requester and purpose and choose **Allow**. The owner can stop the session at any time.

## Codex CLI

```sh
codex plugin marketplace add rainbowbridge-labs/mcp
codex plugin add rainbow-bridge@rainbow-bridge
```

Start a new Codex session to use the installed tools.
