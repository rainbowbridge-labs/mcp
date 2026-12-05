# Installing a Rainbowbridge release

Add `rainbowbridge-labs/mcp` to the Codex plugin marketplace on the Mac that runs the agent. Use an empty Git ref to follow the current marketplace. To select or return to a published version, use its tag as the Git ref, then reinstall the plugin and start a new chat. Older versions can have different Host requirements.

The 0.3.6 plugin alpha runs on Apple silicon Macs. A fresh Codex installation loaded 20 tools and called `list_computers`. The Mac-to-Mac Broker lookup passed. A separately installed Host is required on the shared Mac. The public notarized Host installer and an owner-approved Calculator test are pending. To pin this historical build before a tag is published, use the marketplace commit `5be41ad40b3ad4ed8bcd19331a3c2aa956e93060`.

Each published release includes changes, compatible surfaces, test results, a ZIP and SHA-256 checksums. Download both files to the same directory and run `shasum -a 256 -c SHA256SUMS-plugins`. The release inventories record every packaged file and its executable mode. [Published releases](https://github.com/rainbowbridge-labs/mcp/releases) · [Release inventories](./releases)
