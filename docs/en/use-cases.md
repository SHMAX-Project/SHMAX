# Who should receive each conversation?

[Русский](../ru/use-cases.md) · [All guides](README.md)

## Personal chats

If you use Telegram every day but a few contacts only use MAX, start with a private group just for you. You only need Telegram on your phone for daily messaging. The account owner may need the [official MAX app](max-without-phone.md) to sign in.

[Install SHMAX](installation.md) and follow the [wizard](first-setup.md). Connect the bot, select your MAX chats and create a topic for each. Approve yourself as a sender. Ask someone to send a photo and reply to it in the topic. Check the original MAX chat for the reply and review the [attachment limits](media.md).

## Two teams share one MAX account

Suppose support answers questions about orders and accounting handles invoices. If the teams need different access to conversations, give each team its own private group. Members of a single group may be able to read each other’s topics.

1. Create two private Telegram groups. Enable topics and let the same bot send messages and manage topics in each group.
2. Under **Telegram → Group settings**, request a separate code for each group. Send `/shmax_connect CODE` in the corresponding General topic.
3. Choose the MAX chats for each group. A shared chat can go to both.
4. Under **Users**, choose a group and approve its senders. Repeat for the second team.
5. Verify the destination of a test message and check that a reply from an unapproved sender stays out of MAX.

When someone changes teams, update [send permissions](users-acl.md) and group membership in Telegram. Removing a SHMAX grant leaves earlier messages visible.

## An administrator monitors new conversations

Create a separate private group. Personal chats from the MAX account may appear here. Only invite people allowed to read them.

Enable **Administrator overview** and **Automatically create topic**. Ask someone to start a new conversation in MAX. A topic should appear in the overview. Once a member of the working group replies, the confirmed reply should appear there too. An approved administrator can reply from the overview topic.

SHMAX skips older MAX history. Turning off the overview leaves existing mappings in place. Disable the relevant routes or the [group](multi-group.md) to stop forwarding.

[Missing messages](troubleshooting.md) · [Updates](updates.md) · [Backups](backups.md) · [Moving servers](restore.md) · [Release tests](testing.md)
