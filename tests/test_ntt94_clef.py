"""NTT-94: Tests for clef selection, rendering and note ranges."""

import re
import xml.etree.ElementTree as ET

import pytest

from models import Composition, Note, db


CLEFS = ["treble", "bass", "alto", "tenor"]

VALID_FORM = {
    "title": "Clef Test Piece",
    "key_signature": "C major",
    "time_signature": "4/4",
    "tempo": "100",
}

VALID_NOTE = {
    "pitch": "C",
    "octave": "4",
    "duration": "quarter",
    "accidental": "",
}

SVG_NS = "{http://www.w3.org/2000/svg}"
XLINK = "{http://www.w3.org/1999/xlink}href"


def create_piece(client, clef):
    response = client.post(
        "/compositions/new",
        data={**VALID_FORM, "clef": clef},
    )
    assert response.status_code == 302
    db.session.expire_all()
    return Composition.query.filter_by(
        title=VALID_FORM["title"]
    ).one()


@pytest.mark.parametrize("clef", CLEFS)
def test_create_saves_selected_clef(logged_in_client, clef):
    response = logged_in_client.get("/compositions/new")
    assert response.status_code == 200

    html = response.get_data(as_text=True)
    assert 'name="clef"' in html
    assert f'value="{clef}"' in html

    piece = create_piece(logged_in_client, clef)
    assert piece.clef == clef


@pytest.mark.parametrize("clef", CLEFS)
def test_settings_can_change_clef(logged_in_client, clef):
    original = "bass" if clef == "treble" else "treble"
    piece = create_piece(logged_in_client, original)
    piece_id = piece.id

    response = logged_in_client.post(
        f"/compositions/{piece_id}/settings",
        data={**VALID_FORM, "clef": clef},
    )

    assert response.status_code == 302
    db.session.expire_all()
    saved = db.session.get(Composition, piece_id)
    assert saved.clef == clef


def test_create_rejects_invalid_clef(logged_in_client):
    response = logged_in_client.post(
        "/compositions/new",
        data={**VALID_FORM, "clef": "invalid-clef"},
    )

    assert response.status_code == 400
    assert "Please choose a valid clef." in response.get_data(
        as_text=True
    )
    assert Composition.query.count() == 0


def test_settings_rejects_invalid_clef(logged_in_client):
    piece = create_piece(logged_in_client, "bass")
    piece_id = piece.id

    response = logged_in_client.post(
        f"/compositions/{piece_id}/settings",
        data={**VALID_FORM, "clef": "invalid-clef"},
    )

    assert response.status_code == 400
    assert "Please choose a valid clef." in response.get_data(
        as_text=True
    )

    db.session.expire_all()
    saved = db.session.get(Composition, piece_id)
    assert saved.clef == "bass"


@pytest.mark.parametrize(
    "clef, expected_glyph",
    [
        ("treble", "E050"),
        ("bass", "E062"),
        ("alto", "E05C"),
        ("tenor", "E05C"),
    ],
)
def test_rendered_svg_uses_correct_clef(
    logged_in_client, clef, expected_glyph
):
    piece = create_piece(logged_in_client, clef)

    response = logged_in_client.post(
        f"/compositions/{piece.id}/notes",
        data=VALID_NOTE,
    )
    assert response.status_code == 302

    response = logged_in_client.get(
        f"/compositions/{piece.id}"
    )
    assert response.status_code == 200

    html = response.get_data(as_text=True)
    match = re.search(
        r'<div class="staff-svg">\s*(<svg.*</svg>)\s*</div>',
        html,
        re.S,
    )
    assert match, "The editor has no sheet music SVG"

    root = ET.fromstring(match.group(1))

    clef_groups = [
        element
        for element in root.iter(SVG_NS + "g")
        if "clef" in (element.get("class") or "").split()
    ]

    assert clef_groups, "No clef found in the rendered SVG"

    for group in clef_groups:
        glyphs = []
        for element in group.iter(SVG_NS + "use"):
            href = element.get(XLINK) or element.get("href") or ""
            glyph = re.search(r"#(E[0-9A-F]{3})", href)
            if glyph:
                glyphs.append(glyph.group(1))

        assert glyphs == [expected_glyph]


def test_bass_range_accepts_c2_and_rejects_b1(
    logged_in_client,
):
    piece = create_piece(logged_in_client, "bass")
    piece_id = piece.id
    url = f"/compositions/{piece_id}/notes"

    accepted = logged_in_client.post(
        url,
        data={**VALID_NOTE, "pitch": "C", "octave": "2"},
    )
    assert accepted.status_code == 302

    saved = Note.query.filter_by(
        composition_id=piece_id
    ).one()
    assert (saved.pitch, saved.octave) == ("C", 2)

    rejected = logged_in_client.post(
        url,
        data={**VALID_NOTE, "pitch": "B", "octave": "1"},
    )
    assert rejected.status_code == 400
    assert 'class="flash flash-error"' in rejected.get_data(
        as_text=True
    )

    db.session.expire_all()
    notes = Note.query.filter_by(
        composition_id=piece_id
    ).all()

    assert len(notes) == 1
    assert (notes[0].pitch, notes[0].octave) == ("C", 2)