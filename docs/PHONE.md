# Using Claude Code from your phone

Remote Control lets you carry on a Claude Code chat from the Claude app on your phone. The chat keeps running on
your computer, with your files and your tools, and your phone becomes a second screen for it. It's handy when a
long job is running and you've stepped away, or when Claude stops to ask you something.

Everything here comes from the [Remote Control page](https://code.claude.com/docs/en/remote-control). The examples
use Harbour & Pine, a made-up furniture repair shop run by Dana.

## What you need

- A Pro, Max, Ultra, Team or Enterprise plan.
- Claude Code signed in with your claude.ai account. It doesn't work with an API key.
- The Claude app on your phone (iPhone or Android), signed in to the same account. If you don't have it yet, type
  `/mobile` in Claude Code and it shows a QR code that takes you to the app.

## Turning it on for one chat

1. In the chat on your computer, type `/remote-control` (or the short version, `/rc`).
2. Type `/remote-control` again to see the link and a QR code.
3. Scan it with your phone, or open the link it shows. You can also open the Claude app and find the chat by its
   name.

That's it. Anything you type on the phone goes to the chat on your computer, and you see the replies on both.

## Turning it on for every chat

If you'd like every chat to be ready for your phone without typing anything, type `/config` and turn on
**Enable Remote Control for all sessions**. Turn it off the same way.

There's also a `claude remote-control` command that starts Claude Code in server mode. The docs page explains when
that's the better fit.

## Things to know

- **Your computer has to stay on, and the chat has to keep running.** If the computer sleeps or you close the
  chat, your phone loses it. The phone is only a window into the chat on your computer.
- **Your files stay on your computer.** Nothing is copied to your phone. Your computer only makes outgoing
  connections, so you don't need to open any ports on your router.
- **The conversation is stored on Anthropic's servers** while your phone is connected.
- **You can limit which devices connect.** Remote Control has an optional **Require trusted devices** setting, so
  only devices you've approved can join. The docs page shows where to switch it on.
- **It's the same chat, with the same permissions.** Whatever Claude is allowed to do on your computer, it can do
  when you ask from your phone. If you use auto mode, read [Permissions](PERMISSIONS.md) first.

## A quick example

Dana starts the expert review on her new chair repair page before she leaves the shop, types `/rc` and scans the
code. On the bus home, the fix list arrives on her phone. She types "fix the price line, and drop same-day, we
can't always do it", and the chat on the shop computer carries on with the edit.
