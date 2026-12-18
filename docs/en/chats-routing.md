# Where a reply goes

[Русский](../ru/chats-routing.md) · [All guides](README.md)

Each Telegram topic points to one MAX chat. If you reply in the “Order 42” topic, the message goes to the MAX chat linked to that topic, even if the same person is active in the next topic.

1. In group settings, select a MAX chat and create a topic or choose an existing one.
2. Check the group and topic ID. Review the [sender’s permissions](users-acl.md) in this group.
3. Send a message from MAX. Reply directly to it in Telegram and check where the reply appears.

One MAX chat can reach several groups. When handing a conversation to another team, test the new mapping and disable the old one. Messages already delivered stay in the original group. [Separate team access](multi-group.md).

SHMAX stores `max_chat_id` alongside `telegram_chat_id` and `thread_id`. The `message_map` table matches replies to the original messages. Recording outgoing message IDs helps prevent echoes. SHMAX won’t forward messages from an unknown topic to MAX. Check the [event journal](event-journal.md) if a reply goes missing.
