---
name: hermes-paid-gemini-cdp
description: Use a paid Gemini web UI quota through Hermes Agent by connecting Hermes to a dedicated real Chrome profile over CDP, when the Gemini API route cannot use the paid quota.
license: MIT
---

# Use paid Gemini through Hermes with a dedicated Chrome profile

## Choose the right Gemini route

- Use this route when the task needs the paid Google AI Plus quota inside the Gemini web UI.

- Use the Gemini API route only for API billed work, because the Plus quota applies only inside the Gemini web UI and API use is billed separately.

- Treat a failed API generation call as a quota or demand problem when the models list read succeeds with the same key, and try the web UI route in this skill instead of retrying the API call in a loop.

## Start the dedicated Chrome profile

- Launch a dedicated real Google Chrome profile on the Mac at `~/.hermes/chrome-dedicated` with remote debugging on `http://127.0.0.1:9222`.

- Sign in manually on the Gemini page with no automation present, and choose Use Chrome without an account for the browser itself.

- Confirm the signed in account and the avatar in the living Chrome window before you dispatch Hermes.

- Keep the dedicated Chrome running while Hermes needs it, and relaunch it with the same profile to restore the session after it stops.

- Leave the Relaunch the browser to load your profile data infobar untouched, because CDP survival after that relaunch is unverified.

## Connect Hermes to the live Chrome

- Point only the Hermes verify profile at the live Chrome with `browser.cdp_url=http://127.0.0.1:9222`.

- Dispatch the verify profile on the Mac and let it operate the living logged in Chrome.

- Confirm the Hermes session shows the paid account and that conversations persist before you treat the run as a Plus run.

- Do not assume another Hermes profile can use this route, because only the verify profile carries the CDP setting so far.

## Avoid the failed routes

- Do not move login cookies from Hermes own Chromium into a real browser, because Google invalidated the transplanted session and only the auth cookies were lost on the next unattended launch.

- Do not sign in inside Hermes own browser window, because Google refused that sign in as a browser that may not be secure.

- Do not build on a Gemini CLI personal login or on an Antigravity CLI wrapper, because personal login access for the CLI ended and the wrapper carries a terms of service violation risk.


## Websites

- [Gemini](https://gemini.google.com/) for the paid web UI where you sign in manually in the dedicated Chrome profile and verify the account before Hermes uses it.

## Alternatives for better results

- Use a lower tier Gemini model for light work and reserve the paid web UI run for heavy work that needs the Plus quota.

- Keep Hermes on its free model routing for ordinary work and use this CDP route only when the task needs paid Gemini.
