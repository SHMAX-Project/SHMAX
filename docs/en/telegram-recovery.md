# When Telegram disconnects

[Русский](../ru/telegram-recovery.md) · [All guides](README.md)

Check the [event journal](event-journal.md) for the last message the bot received. After a short outage, give SHMAX time to reconnect with its saved token and settings. MAX and the dashboard can keep running while Telegram reconnects.

## When to expect a retry

For temporary failures the delay starts at about 2 seconds, then 4, then 8 and increases up to a minute. SHMAX varies each interval slightly. It checks a working connection every 15 seconds. If the credentials or configuration are invalid, the next check is in 300 seconds. Review the token and [network settings](telegram-network.md) privately on the server.

Look for `telegram.recovery` in `/api/status`. It includes the current state, attempt count, redacted failure reason and `retry_in_seconds`. A `HEALTHY` result requires a recent check and a working receiver.

## What happens to the bot and proxy

On startup SHMAX checks the local proxy and calls `getMe` with the saved token. A single failed check leaves a working polling loop in place. SHMAX closes a stopped receiver before starting its replacement. Startup, configuration changes and recovery run one at a time. Shutdown cancels the background task and closes the sessions.

An explicit SOCKS5 or HTTP connection stays on that proxy. AUTO tries the last working connection first and then the other configured options in order.

Check `process_running`, `socks_listening` and `telegram_reachable` in `/api/telegram/xray/status`. A `null` value for the last field means there is no recent check through this proxy. Reading the status leaves Xray untouched.

If Telegram is unreachable but the local proxy is listening, SHMAX keeps it running. If Xray stops, SHMAX restarts it with the saved node. Three consecutive readiness failures for the process itself allow a restart with the same configuration. Once the connection returns, [test a conversation both ways](quick-start.md).
