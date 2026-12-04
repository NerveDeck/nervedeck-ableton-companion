# NerveDeck Remote Script for Ableton Live (11 and newer): links Live to NerveDeck's companion hub
# so the NerveDeck `ableton` plugin can drive Live with Live's own Python API. Copy this folder
# into the User Library's "Remote Scripts" folder and pick "NerveDeck" as a Control Surface in
# Live ▸ Settings ▸ Link, Tempo & MIDI (Input and Output: None).


def create_instance(c_instance):
    from .surface import NerveDeck

    return NerveDeck(c_instance)
