
import xml.etree.ElementTree as ET
from types import SimpleNamespace

import pytest
from music21.musicxml.m21ToXml import GeneralObjectExporter
from music_stream import composition_to_stream


@pytest.mark.parametrize(
    "clef_name, expected_sign, expected_line",
    [
        ("treble", "G", "2"),
        ("bass", "F", "4"),
        ("alto", "C", "3"),
        ("tenor", "C", "4"),
    ],
)
def test_c4_with_different_clefs(
    clef_name, expected_sign, expected_line
):
    composition = SimpleNamespace(
        clef=clef_name,
        key_signature=None,
        time_signature="4/4",
        tempo=None,
        notes=[
            SimpleNamespace(
                id=1,
                position=0,
                pitch="C",
                octave=4,
                duration="quarter",
                accidental=None,
                is_rest=False,
            )
        ],
    )

    melody = composition_to_stream(composition)
    musicxml = GeneralObjectExporter(melody).parse()
    root = ET.fromstring(musicxml)

    # Check the clef sent to Verovio.
    assert root.findtext(".//clef/sign") == expected_sign
    assert root.findtext(".//clef/line") == expected_line

    # C4 must remain C4 regardless of the clef.
    assert root.findtext(".//note/pitch/step") == "C"
    assert root.findtext(".//note/pitch/octave") == "4"
