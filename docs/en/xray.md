# Choose an Xray node

[Русский](../ru/xray.md) · [All guides](README.md)

Enter the subscription URL in [Telegram](telegram-network.md) or [MAX](max-network.md) settings. Select a node, apply it and test the connection to that service. MAX and Telegram use separate Xray settings and processes. Test each one if both use a proxy.

SHMAX encrypts the URL in SecretStore. The subscription body is limited to 2 MiB. Supported options include VLESS and Trojan, TCP, WebSocket and gRPC, TLS and REALITY. Vision only works over TCP. SHMAX rejects gRPC with REALITY and Vision.

Before startup SHMAX validates the configuration with `xray run -test`. The temporary file has mode `0600`. SHMAX waits for the local SOCKS listener on `127.0.0.1`, then directs the selected connection through it. The cached node can start after a reboot even when the subscription server is down.

On cancellation or timeout, SHMAX stops the child process and confirms it exited. For Telegram, see [Xray status and recovery](telegram-recovery.md). The build pins Xray v25.3.6 and checks its SHA-256. Xray does not update independently.
