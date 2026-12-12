
import pytest
from compositions import note_range_error


@pytest.mark.parametrize(
    "clef_name, low, high, below, above",
    [
        ("treble", ("A", 3), ("C", 6), ("G", 3), ("D", 6)),
        ("bass", ("C", 2), ("E", 4), ("B", 1), ("F", 4)),
        ("alto", ("B", 2), ("D", 5), ("A", 2), ("E", 5)),
        ("tenor", ("G", 2), ("B", 4), ("F", 2), ("C", 5)),
    ],
)
def test_clef_range(clef_name, low, high, below, above):
    def check(note):
        return note_range_error(
            note[0], note[1], "", "C major", clef_name
        )

    # Notes at the boundaries should be accepted.
    assert check(low) is None
    assert check(high) is None

    # Notes outside the range should be rejected.
    assert check(below) is not None
    assert check(above) is not None
