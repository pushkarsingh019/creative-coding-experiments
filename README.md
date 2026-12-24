# Creative coding experiments

Small visual and interactive experiments by Pushkar Singh, 2023-2024.

| Experiment | What it is | Year |
|---|---|---|
| [Bouncing Balls](bouncing-balls) | 100 balls that change colour when they collide | 2023 |
| [Paint](paint) | A small drawing app with stroke colour and width | 2023 |
| [p5.js Sketches](dgt) | Five sketches plus two class exercises | 2024 |
| [Trigger, Emotion, Action](dgt-story) | An interactive Twine story about how emotions work | 2024 |
| [Gravitational Simulation](creative-coding) | Click to launch objects and watch gravity bend their paths | 2024 |

## Run

```
python3 -m http.server
```

Then open http://localhost:8000. The p5.js sketches need an internet connection.

## Keeping the experiments up to date

The two local sketches in `dgt/` pin the p5.js script with Subresource
Integrity. When changing the version, compare the CDN file with the official
package, then update the URL and SHA-384 digest together in both pages.

After exporting the Twine story again, run `python3 tools/harden_story.py`
and then `python3 tools/harden_story.py --check`. The script recognises
the bundled Harlowe 3.3.8 engine by content and leaves the passages untouched.
It removes the bundled ES6 compatibility shim for legacy browsers, escapes
icon labels and makes three fixed grammar substitutions explicit.
A different engine requires a fresh review. Use a current browser.

To check a new export, open the story, enter a sample name, follow the first
two links and test undo. Open both class exercises in `dgt/` and check that
the flower and 3D shapes render without an integrity error.
