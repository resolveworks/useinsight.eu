# Local data and storage

Insight stores copies of your documents, extracts their contents and builds a search index on your device. Local storage does not mean that no information leaves the device.

## Where Insight stores data

By default, look for the `insight` directory under the local application data directory for your operating system:

- **Linux:** `$XDG_DATA_HOME/insight`, normally `~/.local/share/insight`.
- **macOS:** `~/Library/Application Support/insight`.
- **Windows:** `%LOCALAPPDATA%\insight`.

This directory contains original file data and extractions under `iroh/`, the local index under `search/`, and local conversation histories under `conversations/`. Treat the entire directory as sensitive. The stored files are not a replacement for an organised backup of your originals.

## Protect credentials and copies

The file `settings.json` stores device preferences and any API key you save in plain JSON. If you sign in to ChatGPT or GitHub Copilot, Insight stores sign-in credentials separately in `credentials/`. To remove those credentials from this device, [sign out in Settings](/language-model/). Disabling the provider leaves you signed in.

Protect access to your computer and backups. Do not send your settings file, credentials or data directory with a support request.

**Open original** creates another copy in the application cache for your operating system to open. Moving a file to Trash or [removing a collection](/collections/) does not securely erase file contents from disk.

## When Insight connects to the network

Import, text extraction, OCR and indexing run on this device. OCR can download the models and language packs it needs. Supported release builds check GitHub for updates.

When you ask a question, [the selected language model](/model-privacy/) can receive content from your files. When you [share a collection](/collaborator-access/), colleagues receive copies of the files. These are separate decisions: a private collection can still use a remote model.
