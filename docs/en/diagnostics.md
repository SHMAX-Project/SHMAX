# Check a connection

[Русский](../ru/diagnostics.md) · [All guides](README.md)

If the dashboard opens but replies go missing, check each part of the trip separately.

1. **Application.** Inside the container, `/health/live` checks that the process is running. The `/health/ready` endpoint checks application readiness. At startup the host also checks the [published address and port](reboot-startup.md).
2. **Connections.** Open **Diagnostics**. The page loads the current status when you open it. Refresh to check again. You can also test Telegram in bot settings. For `RECONNECTING`, wait for the next retry. For `VERIFICATION_UNAVAILABLE`, open the [journal](event-journal.md). For `AUTH_REQUIRED`, check [MAX sign-in](max.md).
3. **Delivery.** Choose one chat and an approved sender. Check the incoming message and reply in both apps. If one goes missing, check the [group and mapping](chats-routing.md).

Run `shmax doctor` to check the queue, secret store and sessions. Watchdog snapshots live in `state/watchdogs.json`. MAX and [Telegram](telegram-recovery.md) recover independently.
