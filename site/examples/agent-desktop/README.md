# agent-desktop owned fixture

These are Fieldbook's synthetic inputs, not an upstream conformance suite. They use no account, document, clipboard, browser, model or API key. No Accessibility or Automation permission is requested. The AppKit window is ordered behind existing windows and the CLI uses semantic mode only.

Requirements: macOS with Command Line Tools (`clang`, AppKit), Python 3, and an already prepared agent-desktop 1.4.0 native binary with its release helper beside it. Keep both executables in a test directory; no global install is needed.

From a Fieldbook checkout, with the binary at `work/agent-desktop/native/agent-desktop`:

```sh
python3 site/examples/agent-desktop/run_fixture.py \
  --cli work/agent-desktop/native/agent-desktop \
  --out work/agent-desktop/repro-clean --click
```

`--out` must be empty. It receives the compiled samples, fake HOME, TMPDIR, logs and optional `saved.json`. The wrapper waits for its own app, selects the window belonging to the PID it started, reads it with direct Apple AX and agent-desktop, and terminates the app in `finally`. It never snapshots a menu or another app. `--click` permits one press on the uniquely named `Save fixture` button only if a valid snapshot exists. Without that flag, the run only reads. Successful dispatch is not sufficient: the independent `saved.json` must be exactly `{"count":1,"draft":"synthetic draft"}`.

Observed on macOS 26.6.2 / Apple Silicon / agent-desktop 1.4.0: the window was visible but `accessible:false`; the snapshot failed with `ACTION_NOT_SUPPORTED/window_without_accessibility_element`. Direct AX returned success for `AXWindows` but its item had role `AXApplication` and was CFEqual to the application. No valid ref existed, the click branch was skipped, and no `saved.json` was created. This is a failed GUI task, not a successful click test. The underlying host/AX cause is unconfirmed.

`BackgroundLaunch.swift` is a second launch condition used in the article. It takes an owned `.app` URL, result path, fake HOME and TMPDIR, sets `activates=false` and `addsToRecentItems=false`, and opens only that sample. It does not change privacy settings. A regular AppKit bundle is required to try it; the article records that this variation also failed to expose the window in the tested environment.

The upstream SwiftUI fixture was also attempted at commit `0cb38a8aa9f52837420cd891da51698d7fea81e4`, using its documented macOS 13 target and the local SDK. It failed to compile because the available Swift 6.4 toolchain could not load `SwiftUIMacros.StateMacro`. It is not part of this smaller AppKit reproducer.
