# Understanding sync

Insight copies a shared collection between colleagues’ devices. Receiving the file list, downloading the files and making their contents searchable are separate steps.

## Check the connection

Open the collection and select **Settings**. Under **Share**, look at these four rows:

- **Sync** tells you whether the sync process is running. It does not mean every file is up to date.
- **Relays** shows whether Insight can reach the services that help devices connect. A connected relay does not mean a colleague is online.
- **Peers** distinguishes connections right now from devices that have synced before.
- **Last sync** shows the last exchange since startup, including any error. The counts refer to records exchanged, not the number of complete documents downloaded.

![Collection settings with sync running, connected relays and one connected peer](/screenshots/collection-settings.png)

## Check the files

Open **Files**. **Waiting for content** means the device knows about a file but does not yet have the content it needs. **Text not indexed** means the file’s text is not yet available to local search. Check **Research** for warnings about incomplete results before relying on an answer.

## Work offline and reconnect

You can read files that have already arrived while offline. A remote language model still needs a network connection. When devices reconnect, Insight resumes syncing changes automatically. If this is the first connection and the collection name has not arrived, [retry the invitation](/sharing/).
