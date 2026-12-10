from types import SimpleNamespace

import pytest
from music21 import clef
from music_stream import composition_to_stream


@pytest.mark.parametrize(
    "clef_name, expected_class",
    [
        ("treble", clef.TrebleClef),
        ("bass", clef.BassClef),
        ("alto", clef.AltoClef),
        ("tenor", clef.TenorClef),
    ],
)
def test_selected_clef(clef_name, expected_class):
    composition = SimpleNamespace(
        clef=clef_name,
        key_signature="C major",
        time_signature="4/4",
        tempo=100,
        notes=[],
    )

    melody = composition_to_stream(composition)
    clefs = list(melody.getElementsByClass(clef.Clef))

    assert len(clefs) == 1
    assert isinstance(clefs[0], expected_class)