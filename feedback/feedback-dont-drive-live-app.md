---
name: feedback-dont-drive-live-app
description: "Never click, type or press keys in the app window I am using; passive screenshots and read-only checks only"
type: feedback
---

**Rule:** for an app I have open and am using, only read its state and take passive screenshots.

**Why:** a click was sent into my live dev app window while I was using it. Clicks and key presses land in my session
and break my flow.

**How to apply:** read DOM facts and take screenshots without size overrides. Never open popovers, click, type or press
keys there, and never change its window or device size while I may be looking. For interactive checks use tests or a
separate headless page. Related: [[feedback-headless-browser-checks]], [[feedback-sf-dev-restart]].
