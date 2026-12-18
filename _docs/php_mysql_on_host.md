# PHP and MySQL on our web host

What we found in the ensemble session on 18 December 2026, when we checked whether the website could store data itself (a first step towards replacing HubSpot for the open space sign-up). The spike passed: a PHP page on the live site connected to the database, wrote a row and read it back.

## What the host gives us
- **Host:** Inviso (Swedish), a "web hotel" package. The live site's IP resolves to `mail13.inviso.se`. Emily has the control panel login.
- **Apache** serves the site. The static Jekyll output is uploaded by FTP into the `web` folder.
- **PHP 8.1.34** runs, with the PDO MySQL driver. 8.1 is end-of-life: ask Inviso for a newer version before building on it.
- **One MySQL database** comes with the package:
  - Database name: `wumulo1mysql` (note the `mysql` at the end: `wumulo1` alone gives error 1044).
  - User: `wumulo1dbuser`. Host: `localhost`.
  - The password is set in the control panel (*database user settings → edit*). It is kept in Emily's password manager and in the GitHub Actions secret `DB_PASSWORD`. Never in the repo, chat or the meeting transcript.
  - Leave **remote access** off: PHP on the same host reaches the database locally.
  - The control panel has a backup interval setting (we suggested weekly).

## What the FTP user can and can't do
- It **can't write above `web`** ("Operation not permitted"), so a config file can't live outside the served folder.
- Instead, config goes in **`web/private/`**, with a `.htaccess` that denies all web access. We checked that `https://sammancoaching.org/private/db_config.php` returns **403**.
- `deploy.py` only uploads; it **never deletes** files on the server. Removing a file from the repo leaves it on the server, so delete it by FTP too.

## How the password reaches the server
1. `private/db_config.php` in the repo holds the name, user and host, and the placeholder `__DB_PASSWORD_REPLACED_BY_DEPLOY__`.
2. `_config.yml` has `include: [private/.htaccess]`, because Jekyll skips dotfiles by default.
3. In `.github/workflows/deploy_site.yml`, a step after the Jekyll build replaces the placeholder in `_site/private/db_config.php` with the `DB_PASSWORD` secret, then `deploy.py` uploads `_site` by FTP.

So the real password only exists in GitHub's secret store and on the server.

## The spike
- `db_check.php` (site root) prints the PHP version, then connects using `private/db_config.php`, creates a `spike_check` table, inserts a row and reads back the last 5. On a database error it prints only the error code (1045 = wrong user/password, 1044 = user has no access to that database name).
- **Cleaned up 18 Dec:** `db_check.php` removed from the repo and deleted from the server by FTP. Kept `private/`, the `_config.yml` include and the deploy step for next time. The `spike_check` table (1 row) is harmless; drop it later in the control panel if you like.

## Mistakes we made on the way
- First deploy: error 1045. The password step wasn't deployed yet, so the placeholder was used as the password.
- Second deploy: error 1044. The login worked, but the database name was wrong (`wumulo1` instead of `wumulo1mysql`).
- Every push to `main` deploys, taking a few minutes, so each fix needed a commit, a push and a wait.

## Still to decide
Going this way turns a static, stateless site into one that stores people's data, with GDPR duties: consent, unsubscribe, the right to be forgotten. Options: build it in this site; build a small separate sign-up service on the same host; or use a hosted EU mailing-list service and stay static. Local development would also need PHP and a database (this machine has neither), plus a schema and demo data in the repo.
