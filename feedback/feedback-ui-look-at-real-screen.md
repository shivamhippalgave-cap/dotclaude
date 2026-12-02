---
name: feedback-ui-look-at-real-screen
description: "UI work: faint hairline 'calm' designs read as invisible and ugly; always judge from a screenshot of the real app on real data before calling it done"
type: feedback
---

**Rule:** for any screen change, take a passive screenshot of the real app on real data and look at it yourself before
reporting or merging.

**Why:** I opened a redesigned screen on real data and called it "really ugly": white blocks on a white ground, shrunk
until unreadable, and a list that read like a log. "you are not understanding the main part ... please take the
screenshot and see it automatically and then fix". It had been checked only on sample data and the agent's own captures.

**How to apply:** legibility first: readable text at the opening scale (change the layout, not the zoom), surfaces
clearly apart from the background in both themes, lines strong enough to follow. Run a design critique on real
captures, and tell build agents the same. Related: [[feedback-dont-drive-live-app]].
