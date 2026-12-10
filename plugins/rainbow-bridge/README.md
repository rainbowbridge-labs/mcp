# Rainbowbridge

Use an MCP client on an Apple silicon Mac to operate another Mac with its owner's permission. The plugin includes the MCP server and its transport library. The Mac you want to operate runs the Rainbowbridge app.

## Install on the Mac running Codex

1. In Codex, open **Settings → Plugins → Add → Add plugin marketplace**.
2. Enter `rainbowbridge-labs/mcp` in **Source**. Leave Git ref and Sparse paths empty and choose **Add marketplace**.
3. Open **Browse directory**, select the **Rainbowbridge** marketplace, and install **Rainbowbridge**. If you already installed a local alpha, disable the old copy and select this Git source.
4. Start a new **local** Codex chat on the MacBook. Ask the Rainbowbridge plugin to call `list_computers`. A new installation can reach a Mac that is not yet listed by using its sharing code.

## Share this Mac

If someone sent you here for help, open the [Mac sharing guide](./SHARE.md). It covers Host availability, the six-digit code, and how to allow or end a visit. [한국어 안내](./SHARE.ko.md)

## Try a task on the Mac mini

Open Rainbowbridge on the Mac mini, enable Accessibility and Screen Recording when requested, and choose **Share this Mac**. In a local MacBook Codex Desktop chat, ask Rainbowbridge to calculate 17 × 23 in Calculator on the other Mac. Enter the six digits in the connection card and select **Request access**. After the task, ask Codex to read the result and close the session. In the Mac mini's approval window, check the requester and purpose and choose **Allow**. The owner can stop the session at any time.

## Codex CLI

```sh
codex plugin marketplace add rainbowbridge-labs/mcp
codex plugin add rainbow-bridge@rainbow-bridge
```

Start a new Codex session to use the installed tools.

## Claude Code

Run these commands in the Claude Code session that will operate the Mac. Then start a new session and give it the sharing code and the task.

```text
/plugin marketplace add rainbowbridge-labs/mcp
/plugin install rainbow-bridge@rainbow-bridge
```

## IDEs, SDKs and custom agents

Choose the integration on the computer that actually runs the agent. A local Codex IDE uses its runner’s Codex plugin installation. An SSH workspace, container or cloud worker can have its own configuration.

- A local MCP client on Apple silicon can launch the plugin's `scripts/rainbow-bridge-mcp` over stdio. With the Rainbowbridge desktop app installed, **Connect an agent** can register the server for Claude Desktop or Cursor, or copy a JSON entry for clients that read `mcpServers`.
- A local HTTP client can run the same executable with `--http 127.0.0.1:8765`. Connect to `http://127.0.0.1:8765/mcp` using the bearer token in the private file named at startup.
- For a web client, mobile front end, remote worker or service using Streamable HTTP, configure your operator's HTTPS endpoint ending in `/mcp` and authorize the connection. Give each user a separate OAuth connection. Disconnecting permanently means revoking that connection. The operator supplies this endpoint separately from the Git marketplace address.

Only the shared Mac needs screen access for viewing and Accessibility for input. In every client, request a session with the sharing code and purpose, wait for the owner's decision, perform the task, and close the session. The owner can pause or stop work on the shared Mac.

### Codex SDK

The Codex plugin selects the desktop profile at launch. A direct stdio registration can use `--tool-profile browser`, `clipboard`, `inspect`, `other`, `desktop` or `all`. Each profile includes the session tools. Start a new runner to select another profile. When the SDK manages its own configuration, supply the local MCP executable to the SDK constructor. This discovery example exposes one tool to the model.

```ts
import { Codex } from "@openai/codex-sdk";

const command = process.env.RAINBOWBRIDGE_MCP_COMMAND;
if (!command) throw new Error("Set RAINBOWBRIDGE_MCP_COMMAND to the installed MCP launcher");

const codex = new Codex({
  config: {
    mcp_servers: {
      rainbowbridge_sdk: { command, required: true, enabled_tools: ["list_computers"] },
    },
  },
});
```

Set the variable to the absolute path to the installed plugin’s `scripts/rainbow-bridge-mcp` or the desktop app’s `Contents/MacOS/rainbow-bridge-mcp` on that runner. For an operating session, include `request_session`, the tools the task needs, and `close_session`. Tool selection leaves approval with the owner of the shared Mac.

VS Code's built-in MCP settings use a `servers` object. Its CLI accepts a single server definition with `code --add-mcp`. Give it the name, stdio command and arguments on the machine running the extension host.

## Support

For installation or compatibility problems, include the plugin version, MCP client and operating system in a [marketplace issue](https://github.com/rainbowbridge-labs/mcp/issues). Keep sharing codes, tokens and screen contents private.

Send security reports privately to the [Rainbowbridge maintainers](https://github.com/rainbowbridge-labs/mcp/security/advisories/new).
