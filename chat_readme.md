# Python Socket Chat Application

A lightweight real-time chat app using TCP sockets and threading.

## Quick Start

**1. Start Server**
```bash
python server.py
```

**2. Connect Clients** (open multiple terminals)
```bash
python client.py
```

**3. Chat!**
- Type messages and press Enter
- Type `/quit` to disconnect
- Press `Ctrl+C` to exit

## Example

```
Terminal 1 (Server):
🚀 Server running on 127.0.0.1:5000
✓ ('127.0.0.1', 54321) joined
✓ ('127.0.0.1', 54322) joined
[54321]: Hello!
[54322]: Hi there!

Terminal 2 (Client 1):
=== Chat Room ===
Hello!
[54322]: Hi there!

Terminal 3 (Client 2):
=== Chat Room ===
[54321]: Hello!
Hi there!
```

## Features

- Multi-client support with threading
- Broadcast messaging (messages sent to all except sender)
- Clean connection/disconnection handling
- Port reuse enabled (no "address already in use" errors)
- Graceful shutdown with `Ctrl+C`

## Requirements

Python 3.6+ (no external dependencies)

## Notes

- Uses `localhost (127.0.0.1)` by default
- Port `5000` - change if needed in both files
- Messages limited to 1024 bytes
- Daemon threads for auto-cleanup