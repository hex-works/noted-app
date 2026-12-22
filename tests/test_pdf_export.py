from models import Composition, db


def test_owner_can_download_empty_score(logged_in_client, test_user):
    piece = Composition(
        owner=test_user, title="Empty score", key_signature="G major",
        time_signature="3/4", tempo=90,
    )
    db.session.add(piece)
    db.session.commit()

    response = logged_in_client.get(f"/compositions/{piece.id}/export.pdf")
    assert response.status_code == 200
    assert response.mimetype == "application/pdf"
    assert response.headers["Content-Disposition"] == f"attachment; filename=noted-{piece.id}.pdf"
    assert response.headers["Cache-Control"] == "private, no-store"
    assert response.data.startswith(b"%PDF-")


def test_private_export_requires_ownership(logged_in_client):
    from models import User

    stranger = User(username="stranger", email="stranger@example.com", password_hash="unused")
    piece = Composition(
        owner=stranger, title="Private score", key_signature="C major",
        time_signature="4/4", tempo=100,
    )
    db.session.add(piece)
    db.session.commit()
    url = f"/compositions/{piece.id}/export.pdf"

    assert logged_in_client.get(url).status_code == 404


def test_logged_out_export_redirects_to_login(client):
    response = client.get("/compositions/1/export.pdf")
    assert response.status_code == 302
    assert "/auth/login" in response.headers["Location"]
