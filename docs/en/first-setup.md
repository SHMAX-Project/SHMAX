# Connect MAX and Telegram for the first time

[Русский](../ru/first-setup.md) · [All guides](README.md)

An upgrade keeps your existing settings. If you’re moving SHMAX to a new host, stop the old instance and choose [Restore from backup](restore.md) after step 1.

## Owner and MAX

1. **Administrator.** Open the one-time setup link to create a local SHMAX owner account. Save the password and choose **Start setup**.
2. **MAX network.** Save and test the [connection](max-network.md). You won’t need your phone number until the next step.
3. **MAX account.** Enter the number and wait for the code. Enter your two-factor password if prompted. If MAX requires you to set one up, use the official app first. [Sign-in help](max.md).

## Bot and group

4. **Telegram network.** Select Direct, SOCKS5, HTTP or Xray. For a subscription, fetch the nodes and apply the one you want. Test the [connection](telegram-network.md). MAX keeps its own settings.
5. **Telegram bot.** Send `/newbot` to BotFather to create a [bot](telegram-bot.md). Enter the token in the dashboard and select **Verify and save**. In BotFather choose `/setprivacy` and **Disable**. Leaving the field blank keeps the saved token.
6. **Telegram group.** Create a private group with topics. Make the bot an administrator with permission to send messages and manage topics. Request a one-time code in SHMAX. Send `/shmax_connect CODE` in **General** with your code and wait for confirmation. SHMAX issues a code once the bot can receive commands. [Pairing help](telegram-group.md).

## Chats and delivery

7. **MAX chats.** Choose the first chat and create a topic for it. You can add groups, existing topics and the [administrator overview](multi-group.md) later under **Telegram → Group settings**.
8. **Users.** Select your group, approve a sender and give them a role that allows sending. Telegram administrators need approval too. You can skip member discovery with API ID and API Hash for now.
9. **Test.** If a check fails, go to the component the wizard names, correct the setting and repeat the check. A successful `getMe` means Telegram recognized the bot.
10. **Finish.** Open the [dashboard](dashboard.md). Ask someone to send text and a photo from MAX. Reply in the Telegram topic and check the response in MAX.

## Pause or resume setup

**Back** returns to the preceding step. Select the SHMAX logo or **Home** to exit. The wizard asks about unsaved changes. If a MAX sign-in is in progress, wait for the result before starting another.

**Skip setup** leaves unfinished connections for later. Choose **Resume initial setup** on the dashboard to pick up where you left off. You only create the owner once. If a session later expires, open the settings for that service. The other connection keeps its settings.
