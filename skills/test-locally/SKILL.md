---
name: test-locally
description: Start a working copy of an app on localhost for the user to try, from the right branch, with a test user and realistic data, then give them the link, the sign-in and steps for each criterion. Use this skill whenever someone says "give me localhost", "give me a link to test", "can I test this", "set up test data", "seed a test user" or "how do I test this", when a change is ready for the user to try, and when they ask to stop or clean up a test copy. Do not use it to run only the automated tests, or to deploy an app.
---

# Test Locally

The user should be able to open a link, sign in and try the change, with nothing left to set up. **A link that hasn't been checked isn't ready to give.**

## Step 1: Find the right copy

- Check which branch and folder has the change: `git branch --show-current` and `git worktree list`. The app must run from that folder, not from the main checkout.
- Read the project's README and environment example for how it runs. Follow those over the steps here if they differ.
- See what is already running with `docker ps`. If this branch already has a copy, update it rather than starting a second.

## Step 2: Give it its own space

Several copies can run at once, so nothing may be shared with another one:

- **Settings:** a worktree has no `.env`, as git ignores it. Copy it from the main checkout, or from `.env.example` if there isn't one. Never print its values, and never commit it.
- **Name:** set `COMPOSE_PROJECT_NAME` in this copy's `.env` to the branch in lowercase, such as `tt-20`. This gives it its own containers and its own database.
- **Ports:** pick free ones, and set `APP_PORT`, `VITE_PORT` and `FORWARD_DB_PORT`, with `APP_URL` to match. Check a port is free with `lsof -nP -iTCP:<port> -sTCP:LISTEN`.

Don't stop another copy to free its ports. If the machine is short of memory, ask which can be stopped.

Check that the settings point at the local database, never a live one, **before running anything that changes data**.

## Step 3: Start it

For an app made from `laravel-launchpad`, from its folder:

```
composer install
./vendor/bin/sail up -d
./vendor/bin/sail artisan migrate
./vendor/bin/sail npm install
./vendor/bin/sail npm run build
```

Without _Composer_ on the machine, use the throwaway container in the README. If `APP_KEY` is empty, run `./vendor/bin/sail artisan key:generate`. A built front end is steadier than the development server for trying things out, but needs building again after every change.

The first start can take several minutes. If something makes no progress for much longer than that, look at its logs rather than waiting.

## Step 4: Add a test user and data

- **Always make a test user,** without waiting to be asked, with a made-up address such as `test@example.com` and a simple password used only here. Use the project's own seeder or factories.
- **Add enough data to try every criterion:** the usual case, an empty one, and the awkward ones, such as something long, old, or belonging to another user.
- Use made-up data, never a copy of real data.
- Keep one-off seeding scripts out of the commit. If the data would be useful every time, suggest adding a seeder to the project.

## Step 5: Try it yourself first

1. Check the sign-in page answers.
2. Sign in as the test user, with a browser if you have one, and open the page that changed.
3. Go through each criterion, and look for errors on the page and in the log.

Fix what you find before handing over. If a feature needs a key that isn't set, say which feature won't work and offer the project's stand-in if it has one.

## Step 6: Hand it over

Give the user:

- **The link,** straight to the page that changed.
- **The test user's email and password.**
- **Steps for each criterion,** in order: what to do and what they should see. If one can't be tried by hand, say why and which automated test covers it.
- **Anything that won't work** in this copy.

Then wait for what they find. After a fix, build again and check the page before saying it is ready.

## Step 7: Clean up

When the user has finished, or the work is merged, offer to stop it. From that copy's folder:

```
./vendor/bin/sail down
```

Add `-v` to delete its database too, but only once you have checked `COMPOSE_PROJECT_NAME` is this copy's own name. Never stop or delete a copy this skill didn't start without asking.

## Checklist before finishing

- It runs from the branch with the change, with its own name, ports and database.
- You signed in as the test user and saw the change working.
- The user has the link, the sign-in and steps for every criterion.
- No settings or test scripts were committed, and no other copy was disturbed.
