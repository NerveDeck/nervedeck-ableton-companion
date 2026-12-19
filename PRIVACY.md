# Privacy

The NerveDeck Remote Script for Ableton Live:

- **collects nothing and sends nothing to the internet.** It has no analytics, no telemetry and no
  crash reporting. Its only connection is to the NerveDeck app on your own computer (`127.0.0.1`).
- **reads one file outside Live:** the connection file NerveDeck writes in its own settings folder
  (`companion-hub.json`: a port number and a token that changes every time NerveDeck starts;
  readable only by your user account).
- **answers only NerveDeck**, which asks it to run Live actions and to report what its keys show:
  the transport and its switches, the tempo, track, return track and scene names, mixer levels
  and pan, mute / solo / arm, the selected track, scene and device, and the device's parameter
  names and values. That information goes no further than NerveDeck on the same computer.
- **stores nothing**: no settings and no files of its own.

For NerveDeck itself see the [NerveDeck privacy policy](https://github.com/NerveDeck/nervedeck/blob/master/app/src/legal/privacy.md).
Questions: open an issue at https://github.com/NerveDeck/nervedeck-ableton-companion/issues.
