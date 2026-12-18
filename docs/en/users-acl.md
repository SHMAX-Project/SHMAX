# Who can reply to MAX?

[Русский](../ru/users-acl.md) · [All guides](README.md)

Choose a Telegram group under **Users**. Approve the sender and give them a role with `send_message`. Repeat this in each group where they can reply. A global block takes precedence. Blocked, unapproved, read-only and former members cannot send.

Incoming MAX messages need an active mapping to a verified group. Telegram membership determines who can read the group’s history.

## Member synchronization

To find someone who hasn’t posted yet, [sync the member list](telegram-group.md#automatic-participant-discovery). You’ll need an API ID and API Hash. Keep the API Hash private. Synchronization preserves existing permissions and names. New members start with `read_only`, including Telegram administrators. The bot can also discover authors from messages it receives.

Members can set their name by sending `/setname` in a private chat with the bot.

## Signature in MAX

On the user’s card, edit the MAX signature (“Подпись в MAX”), check the preview and save it. SHMAX stores it in `nickname`. For example, Anna’s reply might appear as `[Anna]: Your order is ready.`

Clear restores the Telegram display name, then @username or the safe fallback. Telegram → MAX text, replies, media captions and text fallbacks receive exactly one prefix. MAX → Telegram author resolution remains unchanged.

Values are trimmed; empty values clear the override. Cyrillic, Latin, emoji and ordinary punctuation are allowed, up to 64 Unicode characters. Newlines and control characters are rejected. Mutation requires an administrative session and CSRF and changes no approval, blocking, role or membership. Member sync, Telegram profile renames and Telegram-admin changes never overwrite the local signature.

[Groups and administrator overview](multi-group.md)
