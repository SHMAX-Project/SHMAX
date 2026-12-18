# Sign in to MAX

[Русский](../ru/max.md) · [All guides](README.md)

Enter the phone number for a regular MAX account in the [wizard](first-setup.md). Wait for the code before requesting another one. Enter the two-factor password in your own dashboard if prompted. If MAX requires you to set up a password first, use the official app, then return to the wizard.

## If the connection drops

| Dashboard status | What to do |
| --- | --- |
| `RECONNECTING` | SHMAX is reconnecting with the saved session. Wait and check the last connection time |
| `VERIFICATION_UNAVAILABLE` | The check couldn’t run. Review the [MAX connection](max-network.md) and [event journal](event-journal.md) |
| `AUTH_REQUIRED` | The session is missing or MAX rejected it. Sign in again in MAX settings |

SHMAX increases the delay between retries. Recovery never requests an SMS code or signs out on your behalf. Keep the saved session while you diagnose a network failure.
