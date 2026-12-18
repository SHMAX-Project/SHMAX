# When your team only needs Telegram

[Install](installation.md) · [Connect an account](max.md) · [Русский](../ru/max-without-phone.md)

Team members can read and answer MAX messages in Telegram on their own phones. The owner signs in to MAX on the server and needs access to the account’s phone number for sign-in and any later verification.

## Personal use

1. Prepare a Debian 13 amd64 server or a suitable VPS.
2. Install SHMAX and sign in to your MAX account through the web dashboard.
3. Connect your Telegram bot to a private group with topics enabled.
4. Choose MAX chats and approve your Telegram user to send replies.
5. Receive and reply from Telegram on your phone or computer.

This separates selected conversations from your main phone without keeping
the MAX mobile app installed just to read chats. The server must stay running
and reach both providers. SHMAX does not need a separate device continuously
running the official MAX app to forward messages.

## Teams and corporate use

An administrator connects a **work MAX account** on a company server or VPS.
Route conversations to separate private Telegram groups and assign MAX send
permissions per group. Staff can reply from Telegram on their own phones.

The server manages the MAX session. Staff do not receive the account's SMS
codes, password or session file. The administrator controls access,
connectivity, backups and updates. One SHMAX instance serves one MAX account
and can serve several Telegram working groups.

Choose destinations and members according to your organization's data-handling
rules. SHMAX does not make Telegram an automatically approved corporate
repository. [Teams and administrator overview](multi-group.md).

## What initial authentication still requires

Have the MAX account ready before starting the wizard.

- You need access to the account's phone number, verification code and 2FA
  password when requested. Enter them only into your own protected SHMAX dashboard.
- MAX's current official help describes registration through
  [an app or the web version](https://help.max.ru/help/about/ustanovka_i_registraciya_v_max/kak_zaregistrirovatsya_v_max).
  Sign in to an existing account in SHMAX.
- When an account already has an active session, MAX may require setting up
  a sign-in password on an authorized device first.
  [Official sign-in conditions](https://help.max.ru/help/account/dostup_k_prophilyu/kak_voiti_v_prophil_max_esli_on_uzhe_est).
- [MAX's 2FA help](https://help.max.ru/help/account/zashshita_prophilya/kak_ustanovit_ili_otklyuchit_parol_dlya_vhoda_v_max)
  says this password cannot be enabled in the web version. The owner may need
  an official client to prepare the account. SHMAX does not bypass 2FA.
- If a session is revoked or the provider requires verification again, the
  owner signs in again. An ordinary temporary network outage does not itself
  require a fresh SMS code.

## Privacy and scope

You select chats and manage the server. Messages still pass through MAX and
Telegram, and the SHMAX server can access the connected account. This is not
anonymization, cross-platform end-to-end encryption or a way to hide an account
from MAX.

Telegram membership controls reading; SHMAX grants control sending. Keep
personal groups private and separate teams where needed. Administrator
overview may include personal chats from the connected account.

SHMAX handles messages and [supported attachments](media.md). Calls, Digital ID, Gosuslugi and payments stay in MAX. [Security](security.md).

The sign-in requirements were checked against MAX help on November 10, 2026. They may change.
