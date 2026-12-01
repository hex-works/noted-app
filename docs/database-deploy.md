# Hosted database setup (NTT-124)

The live app uses Neon PostgreSQL. Its tables and demo account were
already set up by Varuzhan. Database initialization is a one-time manual
step, not an automatic part of every Render deployment.

## Initialize a new hosted database

Use the current main branch with the project virtual environment active
and requirements installed. Obtain the target database connection string
from Neon. Confirm the database and branch before making changes.
Keep credentials out of Git, screenshots, chat, and shell history.

In a local terminal, enter the connection string without displaying it:

    read -r -s DATABASE_URL
    export DATABASE_URL

After the read command, paste the connection string and press Enter.
Then run:

    flask --app app init-db
    flask --app app upgrade-library-db

Stop if either command fails. init-db creates missing tables without
dropping existing ones. upgrade-library-db adds the library timestamp
to older databases, or reports that the database is already up to date.
These commands do not migrate every possible future schema change:
follow the relevant PR's instructions for additional upgrades.

## Repeat-run verification

Verify on a disposable local PostgreSQL database containing a saved piece
and notes. Run both commands twice and confirm they complete without
errors and the existing piece and notes retain their IDs and values.
Do not reset the live database to perform this check.

## Optional demo account

For a fresh demo database only, run:

    flask --app app seed-demo

This creates the demo login: demo / noted-demo-2026.
Re-running seed-demo resets the demo password and deletes and replaces
all pieces belonging to the demo account. It is not a data-preserving
upgrade and must not run automatically on deployment.

## Finish

    unset DATABASE_URL

Open the live app, log in, and confirm saved pieces load and render.
The current app uses the configured database on its next requests;
restart or redeploy only if the hosting configuration also changed.
