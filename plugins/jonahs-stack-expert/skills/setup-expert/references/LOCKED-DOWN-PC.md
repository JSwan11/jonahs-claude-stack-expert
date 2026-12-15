# When an app won't connect on a locked-down PC

Read this to the user, in your own plain words, when a connector (Calendar, Gmail, GitHub, Drive or any other)
fails to connect or doesn't answer its test. It's common on Windows PCs with extra security turned up, and on work
computers. It's almost never the plugin. The fix is usually one setting, and if it isn't, you skip that app and
carry on.

## First, say this
"This app didn't connect. That usually means a security setting on this computer is stopping the sign-in.
Nothing's broken. Let's check four quick things. If none of them fix it, we'll skip this app for now and
keep going with the rest. Nothing else in the setup depends on it."

## The four checks, one at a time
Ask about each one and wait for the answer before the next. Never ask them to switch off their antivirus, their
firewall or their PC's security altogether.

1. **Did a sign-in page open in your browser?**
   If nothing opened, the browser may be blocked from opening by itself. Have them check that a default browser is
   set (Windows Settings, then Apps, then Default apps). Then quit the Claude app all the way (not just closing
   the window), reopen it and try once more.
2. **Did the browser say you're signed in, but Claude never noticed?**
   The hand-back from the browser to the app is being stopped. Try connecting from the website instead:
   claude.ai/customize/connectors in their browser. Connectors added there show up in the app too. Then quit and
   reopen the app and run the test again.
3. **Is this a work or school computer, or do you use a VPN?**
   A work PC's IT team often blocks new sign-ins, and on a Team or Enterprise Claude plan an admin may need to
   turn the connector on first. Offer to write a short note for them to send to their IT person or admin (you
   draft it, they send it). If they use a VPN on their own PC, they can pause it for one try and turn it back on
   straight after.
4. **Does your security software show something it blocked?**
   Many security tools keep a list of what they blocked. If the Claude app or the sign-in shows up there, it's
   their call whether to allow just that one thing. You don't change security settings for them.

## Then skip and carry on
If the four checks don't fix it, or they'd rather not dig into it:
- Say "No problem, we'll skip this one" and move on to the next app or the next step.
- Write it in setup-log.md as `SKIPPED: <app>, <what happened in one line>`, and add it to MY-STACK.md under
  "To try later".
- The weekly checkup (Part 8) lists skipped apps, so it comes back up without anyone having to remember.
- They can still use that app the old way: copy what they need and paste it into the chat.

## Never
- Ask them to turn off their antivirus, firewall or Windows security, or to run a "fix" tool from a search result.
- Ask for, show or paste a password, key or token, even if a page says it would make the connection work.
- Keep retrying the same failed step. Two tries, then skip.
