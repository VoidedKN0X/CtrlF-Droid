# Changelog

Changes to the CtrlF-Droid repo itself: how it checks, signs and publishes the Ctrl apps. Each app's own changes are in that app's changelog and show up as "What's new" in your F-Droid client.

## Unreleased

### New

- **FluxCtrl joins the repo.** FluxCtrl, the native client for Fluxer, the free and open chat platform (fluxer.com and self-hosted servers: chats, groups, communities, channels, threads and forums with Fluxer's markdown, attachments, embeds, polls and reactions; voice and video calls through the server's LiveKit; sign-in with Fluxer's proof-of-work check solved on the phone; notifications that follow your settings on the server from its own background connection, so without Google), is added to `apps.txt` with a store listing in `metadata/com.vknxworks.fluxctrl.yml`: English, Dutch, French and German summary and description written from FluxCtrl's README, category Internet, and its release signing key pinned in `AllowedAPKSigningKeys` (SHA-256 `b61585a81741755d9d76f6ec400e39c3eae6914f5200e942f96acfbd6913a304`, matching the fingerprint in FluxCtrl's README, SECURITY.md and build workflow). Fluxer is free software (AGPL-3.0) that anyone can host, so there's no NonFreeNet anti-feature. Its store icon is rendered by the *Render app icons* run like the others. The README's app table names FluxCtrl too.
- **CordCtrl joins the repo.** CordCtrl, the unofficial, native Discord client (servers, channels, threads, forums and DMs with Discord markdown, attachments, embeds, polls, reactions and slash commands; sign-in on Discord's own page or by QR code; notifications that follow your Discord settings from its own background connection, so without Google), is added to `apps.txt` with a store listing in `metadata/com.vknxworks.cordctrl.yml`: English, Dutch, French and German summary and description written from CordCtrl's README, category Internet, the NonFreeNet anti-feature (it talks to Discord), and its release signing key pinned in `AllowedAPKSigningKeys` (SHA-256 `3920809f98e62b8956a2b32f50845cd32fa408ac9273646b4537243e7ce322dc`, matching the fingerprint in CordCtrl's README, SECURITY.md and build workflow). Its store icon is rendered by the *Render app icons* run like the others. The README's app table names CordCtrl too.
- **ReelCtrl joins the repo.** ReelCtrl, the video and music player for the files on the phone and network streams (gestures, subtitles with delays, 10-band equalizer, background playback with lock-screen controls, playlists, picture-in-picture), is added to `apps.txt` with a store listing in `metadata/com.vknxworks.reelctrl.yml`: English, Dutch, French and German summary and description written from ReelCtrl's README, category Multimedia, and its release signing key pinned in `AllowedAPKSigningKeys` (SHA-256 `402dcec82ca0fdc1a9585a11384b6bd690d0586d010a2e4925dc3eac24631f6e`, matching the fingerprint in ReelCtrl's README, SECURITY.md and build workflow). Its store icon is rendered by the *Render app icons* run like the others. The README's app table names ReelCtrl too.
- **RedCtrl joins the repo.** RedCtrl, the unofficial Reddit client through Reddit's official API with your own app id (feeds, communities, posts with markdown, pictures, galleries and videos, the full comment tree, voting, posting, the inbox with notifications, profiles, search and an encrypted history; no ads, no promoted posts, no trackers), is added to `apps.txt` with a store listing in `metadata/com.vknxworks.redctrl.yml`: English, Dutch, French and German summary and description written from RedCtrl's README, categories Internet and Reading, the NonFreeNet anti-feature (Reddit's API), and its release signing key pinned in `AllowedAPKSigningKeys` (SHA-256 `b81083470a63a773559282a60b3dcc55c7bff325b8c83125c3fdf9a94cf3021f`, matching the fingerprint in RedCtrl's README, SECURITY.md and build workflow). Its store icon is rendered by the *Render app icons* run like the others. The README's app table names RedCtrl too.
- **TubeCtrl joins the repo.** TubeCtrl, YouTube without ads with SponsorBlock, Return YouTube Dislike and DeArrow built in (InnerTube client with Media3, Shorts, mini player and picture-in-picture, background playback, an encrypted on-phone library with subscriptions, history and playlists, imports from Takeout, NewPipe, FreeTube and LibreTube, optional Google sign-in), is added to `apps.txt` with a store listing in `metadata/com.vknxworks.tubectrl.yml`: English, Dutch, French and German summary and description written from TubeCtrl's README, categories Multimedia and Internet, the NonFreeNet anti-feature (YouTube), and its release signing key pinned in `AllowedAPKSigningKeys` (SHA-256 `aab8b4a609ec1a344a7ed108f45bf5f12f871026ba8c36d4bd34b639471d6309`, matching the fingerprint in TubeCtrl's README, SECURITY.md and build workflow). Its store icon is rendered by the *Render app icons* run like the others. The README's app table names TubeCtrl too.
- **HomeCtrl joins the repo.** HomeCtrl, the native Home Assistant app (your dashboards drawn natively, every control, history, Activity, Assist, and Home Assistant's notifications and battery sensors without Google services), is added to `apps.txt` with a store listing in `metadata/com.vknxworks.homectrl.yml`: English, Dutch, French and German summary and description written from HomeCtrl's README, categories Connectivity and System, and its release signing key pinned in `AllowedAPKSigningKeys` (SHA-256 `bbbb45c81a6a294685f78e988e791faf7f07f274fddbc8b521767d13b81a6bcc`, matching the fingerprint in HomeCtrl's README, SECURITY.md and build workflow). Its store icon is rendered by the *Render app icons* run like the others. The README's app table names HomeCtrl too.
- **LinkCtrl joins the repo.** LinkCtrl, the Ctrl series' KDE Connect client (protocol 8: pairs with KDE Connect, GSConnect and Valent; files, text and links both ways, clipboard, notifications both ways with buttons and replies, the computer's music and a touchpad, keyboard and presenter, find my phone, battery, SMS, calls, contacts, mobile signal; "Run in the background" as a connected-device service), is added to `apps.txt` with a store listing in `metadata/com.vknxworks.linkctrl.yml`: English, Dutch, French and German summary and description written from LinkCtrl's README, category Connectivity, and its release signing key pinned in `AllowedAPKSigningKeys` (SHA-256 `06ef9aee917aba8a32f5a2fb81c1bc4e9a0c87884700e7bcb0b058290af72871`, matching the fingerprint in LinkCtrl's README, SECURITY.md and build workflow). Its store icon is rendered by the *Render app icons* run like the others. The README's app table names LinkCtrl too.
- **SendCtrl joins the repo.** SendCtrl, the LocalSend-compatible way to send files, folders, text and links to nearby devices over your own network (works with the official LocalSend apps and SendCtrl for Linux; HTTPS with its own certificate, PIN, Quick save, share via link, an encrypted receive history, optional background receiving), is added to `apps.txt` with a store listing in `metadata/com.vknxworks.sendctrl.yml`: English, Dutch, French and German summary and description written from SendCtrl's README, category Connectivity, and its release signing key pinned in `AllowedAPKSigningKeys` (SHA-256 `3fb10eb08da089d8ca10595cb6f7b248a456e307d10bb48fc758ada5b4aaa723`, matching the fingerprint in SendCtrl's README, SECURITY.md and build workflow). Its store icon is rendered by the *Render app icons* run like the others. The README's app table names SendCtrl too.
- **AskCtrl joins the repo.** AskCtrl, the private AI chat client for Claude, OpenAI and OpenAI-compatible servers with your own API keys (streaming answers with branches, Markdown with code colours and maths, thinking, web search, attachments, projects, a usage and cost counter, chats encrypted at rest), is added to `apps.txt` with a store listing in `metadata/com.vknxworks.askctrl.yml`: English, Dutch, French and German summary and description written from AskCtrl's README, category Internet, and its release signing key pinned in `AllowedAPKSigningKeys` (SHA-256 `1495b97ccb51b071ba13c59e695099e79c85ec7b08ca02b9d2fdc3aa8c869010`, matching the fingerprint in AskCtrl's README, SECURITY.md and build workflow). Its store icon is rendered by the *Render app icons* run like the others. The README's app table names AskCtrl too.
- **VaultCtrl joins the repo.** VaultCtrl, the native password manager for Bitwarden and Vaultwarden (the Bitwarden client protocol on the phone: logins with two-step login, the whole vault with every item type, autofill, Send, generator, vault health, PIN and fingerprint unlock), is added to `apps.txt` with a store listing in `metadata/com.vknxworks.vaultctrl.yml`: English, Dutch, French and German summary and description written from VaultCtrl's README, category Security, and its release signing key pinned in `AllowedAPKSigningKeys` (SHA-256 `c846cba1657aaff208f312872ea45d2fb54505d6c31b81264144076d203ec358`, matching the fingerprint in VaultCtrl's README, SECURITY.md and build workflow). Its store icon is rendered by the *Render app icons* run like the others. The README's app table names VaultCtrl too.
- **BinCtrl joins the repo.** BinCtrl, the waste collection calendar for Belgium on the public Recycle! data of Fost Plus (upcoming collections with the fractions' logos, holiday changes, a month calendar, reminders the evening before or the morning of, the sorting guide with search, recycling parks with opening hours, an .ics export for your calendar app, everything kept encrypted and shown offline), is added to `apps.txt` with a store listing in `metadata/com.vknxworks.binctrl.yml`: English, Dutch, French and German summary and description written from BinCtrl's README, category Time, and its release signing key pinned in `AllowedAPKSigningKeys` (SHA-256 `c76f446f0cf58b300f6638eac932ceca4deba6414bd7cd1d27ce41ee03869082`, matching the fingerprint in BinCtrl's README, SECURITY.md and build workflow). Its store icon is rendered by the *Render app icons* run like the others. The README's app table names BinCtrl too.
- **SkyCtrl joins the repo.** SkyCtrl, the weather app without an account (Open-Meteo or MET Norway forecasts, the next 2 hours of rain, hourly charts, 16 days, air quality and pollen, MeteoAlarm warnings, sun and moon, notifications, current location from Android's own location service), is added to `apps.txt` with a store listing in `metadata/com.vknxworks.skyctrl.yml`: English, Dutch, French and German summary and description written from SkyCtrl's README, category Science & Education, and its release signing key pinned in `AllowedAPKSigningKeys` (SHA-256 `b90c5e78da87d0831f4a196ee4c6263d3e03528339981f71642e42663e406abc`, matching the fingerprint in SkyCtrl's README, SECURITY.md and build workflow). Its store icon is rendered by the *Render app icons* run like the others. The README's app table names SkyCtrl too.
- **DocCtrl joins the repo.** DocCtrl, the private, offline viewer for PDFs, EPUB e-books, comic books and pictures (search, text selection, forms, outline, bookmarks and notes, night and sepia page colours, an encrypted list of recent documents), is added to `apps.txt` with a store listing in `metadata/com.vknxworks.docctrl.yml`: English, Dutch, French and German summary and description written from DocCtrl's README, category Reading, and its release signing key pinned in `AllowedAPKSigningKeys` (SHA-256 `d81dd19d4d5c7a0eb87cbd265a333ad914199481ac29159091ea4bcc65b18da7`, matching the fingerprint in DocCtrl's README, SECURITY.md and build workflow). Its store icon is rendered by the *Render app icons* run like the others. The README's app table names DocCtrl too.
- **AuthCtrl joins the repo.** AuthCtrl, the new offline two-factor authenticator (TOTP, HOTP, Steam Guard, Yandex and mOTP codes in a vault encrypted with your password and optional fingerprint, imports from Aegis, 2FAS, andOTP and Google Authenticator, and automatic encrypted backups in the Aegis format), is added to `apps.txt` with a store listing in `metadata/com.vknxworks.authctrl.yml`: English, Dutch, French and German summary and description written from AuthCtrl's README, category Security, and its release signing key pinned in `AllowedAPKSigningKeys` (SHA-256 `95ea1e8bdbeceeffc4881cab379e1b868a44f37871e6167c7b58e1ad73b113f3`, matching the fingerprint in AuthCtrl's README, SECURITY.md and build workflow, and the signer of its v0.1.0 release APK). Its store icon is rendered by the *Render app icons* run like the others. The README's app table and its list of offline apps name AuthCtrl too.
- **DiagCtrl joins the repo.** DiagCtrl, the new offline phone test app (22 tests for the screen, sound, cameras, sensors, buttons, wireless, battery, charging, storage and memory, with PDF reports for repairs and resale), is added to `apps.txt` with a store listing in `metadata/com.vknxworks.diagctrl.yml`: English, Dutch, French and German summary and description written from DiagCtrl's README, category System, and its release signing key pinned in `AllowedAPKSigningKeys` (SHA-256 `9c91e86e9be76781898e34ed44ab24d906f703a91fee35be9427551b92687ced`, read from the v0.1.3 release APK and matching the fingerprint in DiagCtrl's README, SECURITY.md and build workflow). Its store icon is rendered by the *Render app icons* run like the others. The README's app table and its list of offline apps name DiagCtrl too.

### Security

- **The repo signing key's fingerprint is pinned.** Until now the update run worked out the fingerprint from whatever key was in the `REPO_KEYSTORE_BASE64` secret and checked the live repo against that same value, so a replaced or wrong key would have signed and published with a green run (store apps would then refuse the index, but the run wouldn't say so). The fingerprint `CC7C475EAC66B2B0A1214A3F8CA534F85A3CFC49CC2A148B151D6A7BD1A36F29` is now written in the workflow as `EXPECTED_REPO_FINGERPRINT`, like the apps pin their own release key. *Set up the repo signing key* stops the run, before anything is signed, if the key has any other fingerprint; the check after publishing checks the live repo against the pinned value; and a new step at the start of the run makes sure README.md and SECURITY.md show the same fingerprint (both now do).
- **The icon workflow no longer parses other repos' files where it could push.** *Render app icons* used to clone all the app repos, render their icons and push the result in one job that had `contents: write` and `actions: write` (the token was only handed to the final push, but it was available to that runner). It is now two jobs. `render` clones and renders with `permissions: {}` (no token rights at all) and hands the PNGs on as a short-lived artifact. `commit`, the only job that may push, never touches the app repos: it checks that the artifact holds exactly one regular PNG file per app in `apps.txt`, each 512x512, at most 1 MiB, at `metadata/<package>/en-US/icon.png` for a package that has a listing here (anything else, a symlink or a stray file stops the run), then copies them in, commits only changed icons, pushes and starts *Update F-Droid repo*.
- **The repo signing key is meant for `main` only.** The update run's build job (the one that signs the index for all 37 apps) now runs in a GitHub environment called `repo-signing`. Once the signing secrets are moved into that environment and its deployment branches are limited to `main` (a settings change in GitHub, see the README), a workflow run from any other branch, for example a pushed branch with an edited workflow, can no longer read the key. Until the secrets are moved, the run keeps working exactly as before with the repository secrets.
- **A missing live index no longer switches off the check for disappearing apps.** Before every publish the run compares the apps about to be published with the live repo, so an app can't quietly vanish. If GitHub Pages answered "not found" for the live index, the run took that as a first publish and skipped the check with only a warning, so a misconfigured or briefly missing Pages site could let a run that lost an app publish without the guard. Now a "not found" stops the run like any other error, unless the run was started by hand with the new **First publish** switch on.
- **Build-runner details are no longer published.** The F-Droid tools write status files next to the repo (`repo/status/running.json` and `update.json`: their command line, the runner's operating system, tool paths and the list of changed and untracked files in the checkout) and their own generic `repo/index.html` page with `index.png`, which linked to fdroid.link. These were copied onto the website. They are now left out; store apps never used them. Opening the repo address in a browser now shows a short CtrlF-Droid page pointing to the main page instead of the generic F-Droid one.

### Fixed

- **Store icons render again, with the apps' new icons.** *Render app icons* had failed since 7 December at the first app (AdCtrl) with "Can't find @mipmap/ic_launcher_object", so no icon changes reached the store and DiagCtrl had no store icon. The apps' new adaptive icons put a drawn object (WebP bitmaps per screen density, with a separate dark-theme version) on a vector tile, and `scripts/render_icons.py` only understood vector XML in `drawable` folders. It now looks up `@drawable/...` and `@mipmap/...` layers the way Android does for a light-theme phone: night, language and other non-density folders are skipped, an XML drawable without a density wins, and otherwise the PNG or WebP with the highest density (xxxhdpi, 432 px for the apps) is used and drawn over the full 108x108 layer. `<bitmap>` wrappers and `mipmap-anydpi-v26` work too. The monochrome layer (for themed icons) isn't used for the store icon. All 38 apps, DiagCtrl included, render with their new icon.
  - Same safety rules as before: nothing from the app repos is run, only read. Bitmaps are only checked and embedded as they are: they must start with a real PNG or WebP header, be at most 4 MiB and between 16 and 4096 pixels a side; XML files are at most 1 MiB; references must look like `@drawable/name` or `@mipmap/name`; symlinked files and folders are ignored. The workflow also renders each icon without its foreground and stops if the two look the same, because the SVG renderer quietly skips a picture it can't decode.
  - New `tests/test_render_icons.py` covers this: WebP and PNG foregrounds, highest density, light over dark, vector-only icons, `<bitmap>` wrappers, and refusing a missing layer, a fake or oversized bitmap, a symlink and a bad reference. The update run runs it with the other tests.
- **The website no longer promises more than the apps do.** "Why you can trust these apps" said the server apps only talk to the servers you add. It now says what each kind of app talks to, like the README: the server apps only your servers (LijnCtrl De Lijn's API with your own key), the offline apps nothing, the device apps only your devices apart from one anonymous firmware check where an app's page says so, MapsCtrl only for the map, routing and elevation downloads you choose and Transitous when you pick Transit, and push notifications through your own ntfy server. The README now names MapsCtrl's routing, elevation and Transitous use too.

### Changed

- **Tests for the publish check.** `tests/test_check_published.py` checks that a "not found" only counts as a first publish when it is allowed, and the update run runs these tests before anything is signed.

## 2026-11-21

### Listings

- **Every store listing rewritten from the apps' current READMEs.** The English summary and description of all 37 apps were out of date. They now follow each app's README as it is after the 21 November releases (Features, permissions, what the app connects to, "works fully offline"), in the same layout as before: a short intro, one bullet per feature, a permissions or "only talks to" paragraph, and the Google-free, telemetry-free and open-source paragraphs. Nothing is claimed that the README doesn't say.
  - **Widgets and Quick Settings tiles are gone from the listings.** 15 listings still described home-screen widgets and Quick Settings tiles that were removed from the apps. Only WakeCtrl's listing still mentions a tile, because WakeCtrl kept its Quick Settings tile. App shortcuts (long-press on the app icon) are still listed where the app has them. LijnCtrl's permission line no longer says "run at startup and keep awake" are for a widget; they are for the disruption checks.
  - **ChatCtrl no longer says it sends locations.** It now says that ChatCtrl shows locations (also live ones) that others send on an OpenStreetMap map, that you can send a spot you pick on the map yourself, and that it never reads where your phone is and has no location permission.
  - **The features added on 21 November are in,** for example AdCtrl's DHCP, encryption status, pause at a set time and copy settings to another server, CallCtrl's call screening, call recording through Shizuku, notes, reminders and quiet mode, and the new export/import, encrypted storage and other additions in the other apps.
  - **Permission lines updated** where an app's permissions changed: for example CallCtrl (Shizuku, run at startup), ShutterCtrl (optional Bluetooth for the remote and optional location for geotagging; the old listing said it had neither), MailCtrl (a foreground service for the open IMAP connection), and "hiding other apps' floating windows over the PIN screen" in the apps that list it.
  - **Honest testing notes** for the apps whose README says they haven't been tried on real hardware yet: ShutterCtrl (Canon cameras), SoundCtrl (JBL), TalkCtrl (Cardo) and TapoCtrl (Tapo).
- **Every listing in French and German too.** All 37 apps now also have a French (`fr`, "vous") and a German (`de`, "du") summary and description, with the same structure as the English one. The Dutch listings (`nl`, informal Belgian Dutch with "je") were rewritten to match the new English text. Product names, Ctrl app names, units and technical names are left as they are. F-Droid, Droid-ify and Neo Store show the listing in your phone's language; any other language still gets English. "What's new" stays in English, because it comes from each app's English release notes.
- **The listing check and the website know about the new languages.** `scripts/listing.py` now expects `nl`, `fr` and `de` (a missing one is only a warning, as before), and the app pages and landing page on the website name French and German too. The README explains where the French and German text goes.

### New

- **Every listing in Dutch.** All 37 apps now have a Dutch summary and description next to the English one. F-Droid, Droid-ify and Neo Store show the listing in your phone's language: Dutch on a phone set to Dutch, English on every other phone. "What's new" stays in English, because it comes from each app's English release notes.
- **Room for screenshots.** A listing can now show screenshots: real screenshots of an app go in `metadata/<package>/en-US/phoneScreenshots/` (01.png, 02.png …) and F-Droid publishes them with the app. None are added yet; they will be taken from the apps themselves.
- **Roll back to an earlier version.** Besides the latest release, the repo now keeps the APKs of the two releases before it for every app. In your F-Droid client, open an app and pick an older version under Versions if an update causes trouble (Android only installs an older version after you uninstall the newer one, which deletes the app's data). The rollback copies go through exactly the same checks as the latest version, and one more: each must have a lower version number than the latest. Any failure still stops the run before anything is signed. GitHub Pages sites may be no larger than 1 GB, so if all APKs together go over 900 MiB, the new `scripts/rollback_budget.py` leaves out rollback copies, the oldest and biggest first; the latest version of an app is never left out. Each version gets its own "What's new" from its release notes.
- **A page for every app** on the website, built from the signed index: its description, screenshots (once they are added), a plain-language summary of its permissions grouped into "asks you first", "only if you switch it on in Android's settings" and "allowed when installed" (with "No internet access" for apps without it), and every version in the repo with its date, size, SHA-256 and links to the APK, the GitHub release and its build attestations. The landing page's app cards now open these pages.
- **A verification page** (`verify.html`) listing every APK in the repo with its SHA-256, signing certificate and the `gh attestation verify` command that checks it was built by the app's own GitHub workflow, plus how to check a download with `sha256sum` and `apksigner`.
- **"Last updated" and a feed.** The landing page shows the newest app update and when the repo was last checked and signed, every app card shows when it was last updated, and `feed.xml` is an Atom feed of every version in the repo (with its "What's new"), newest first, for any feed reader.

- **Ready for a mirror.** A mirror is a second address with an exact copy of the signed repo, which store apps use when GitHub Pages can't be reached. The new `scripts/mirror_sync.py` keeps a copy on a server you control: it downloads the live repo, checks the index signature and fingerprint with the official F-Droid tools and the SHA-256 of every file against the signed index, and only then swaps the new copy in, so a broken download never replaces a good mirror. Mirrors are listed in `config/mirrors.yml`, the file `fdroid update` reads for this; the listing check makes sure each is an `https://…/fdroid` address. No mirror is listed yet: the README's new "Mirror" section has the steps to set one up.

### Security

- **Every publish is checked on the live site.** A new last job, after the repo is published to GitHub Pages, downloads the live index the way a store app does (signature and fingerprint checked with the F-Droid tools), waits up to ten minutes until it is the index this run signed, then checks that every app this run published is in it and that every file the index lists (APKs, icons, screenshots) is served with the right size. Mirrors in `config/mirrors.yml` get the same check, as a warning only.
- **Every download is checked against the SHA-256 GitHub lists for it.** GitHub now publishes a SHA-256 digest for each release file. `scripts/add_apk.py` compares the downloaded APK with it and stops the run on a mismatch, before the signature checks. A release file without a digest is still checked by signature, as before.
- **The website can't show a different APK than the one that was checked.** `scripts/build_site.py` compares the SHA-256 of every APK in the signed index with the one recorded when the download was checked, and stops the run (nothing is published) if they differ.

### Changed

- **The listing text moved out of the `.yml` files.** Each app's summary and description now live in `metadata/<package>/en-US/summary.txt` and `description.txt`, with the Dutch ones in `metadata/<package>/nl/`. This is the layout F-Droid documents for translated listings: a `Summary` or `Description` in the `.yml` would be shown on every phone and hide the translations. The English text is unchanged, except LumenCtrl's summary, which was 83 characters and is now 80 ("…AI masks, AI Denoise, HDR"), because F-Droid cuts summaries off after 80.
- **The listing check covers the new files.** `scripts/check_metadata.py` (the first step of every run, with the rules in the new `scripts/listing.py`) now also stops the run when an app has no English summary or description, when a summary is more than one line or longer than 80 characters or a description longer than 4000, when a `.yml` still has `Summary` or `Description`, when a language folder isn't a language code F-Droid understands (like `nl_BE`), when a listing folder holds a file F-Droid wouldn't use, or when a screenshot isn't a real PNG or JPEG, is over 4 MB or one of more than 12. An app without a Dutch listing is only a warning.
- The README explains where the listing text, the translations and the screenshots go.

## 2026-11-20

### Fixed

- **A GitHub hiccup can no longer make an app vanish from the repo.** Until now, when downloading an app's latest release failed for any reason (GitHub briefly down, a rate limit, a broken connection), the update run printed "No APK found", carried on, and signed and published an index without that app. In your F-Droid client the app then looked removed until a later run brought it back. The run now asks GitHub for each app's latest release first and tells the cases apart: only "this app has no release yet" (GitHub answers 404) or "its latest release has no APK" skips the app. Anything else is tried up to four times (waiting 15, 30 and 45 seconds in between) and then stops the run before anything is signed or published, so the current repo stays live. It also checks that it got as many APKs as the release lists, and the APK and the "What's new" text now always come from the same release.

### Security

- **Published apps are compared with the live repo before every publish.** A new script, `scripts/check_published.py`, fetches the index that is live right now and checks that every app in it is still there, once on the checked APKs before the signing key is touched and once more on the index `fdroid update` wrote, before the website is built. If an app that is live and still in `apps.txt` would be missing (for example because its latest release lost its APK), the run stops and nothing is published. An app only leaves the repo when you take its line out of `apps.txt` or delete its listing. If the live index can't be read after four attempts the run stops too; only a plain "not found" (nothing published yet) lets it through, with a warning. The live index is used as a list of app names and nothing else.

### Project

- **Mistakes in a listing are caught in the first seconds of a run.** A new first step, `scripts/check_metadata.py`, reads `apps.txt` and every `metadata/*.yml` before anything is downloaded and names each problem in its own error: a line in `apps.txt` that isn't `owner/repo` or is there twice, a listing that isn't valid YAML (like the colon in TalkCtrl's summary that held back every update from 12 to 19 November), a missing `Name` or `Summary`, a `SourceCode` that isn't a `https://github.com/<owner>/<repo>` link, an `AllowedAPKSigningKeys` that isn't a list of SHA-256 fingerprints, two listings for the same repo, or an app in `apps.txt` without a listing. A listing whose app isn't in `apps.txt` is only a warning. It uses the YAML reader that is already installed with the F-Droid tools, so nothing new is installed. One bad listing still holds back the whole update, as before; it is now just named clearly and at once.
- The README's "How it works" and "Maintaining" and SECURITY.md describe the new checks and how to remove an app on purpose.

Nothing changes in the apps, the signing key or the website. These workflow changes were checked with test doubles for GitHub and for the live index, not yet in a real run; the first run after this lands is the real test.

## 2026-11-19

### Fixed

- **The repo updates again.** Since TalkCtrl was added on 12 November, almost every update run stopped before signing anything: TalkCtrl's listing had a colon in its one-line summary ("Cardo intercoms: settings, …"), which made the file invalid, and one app failing its checks holds back the whole update. The apps in the repo stayed as they were, so new versions of the other apps didn't show up in your F-Droid client, and GitHub sent a "run failed" mail every three hours. The summary is now quoted and the listing reads correctly.

## 2026-11-13

### Removed

- **LauncherCtrl** is no longer part of the Ctrl series and is gone from this repo. If you installed it, switch your home screen back first (Settings > Apps > Default apps > Home app), then uninstall it.

### Changed

- **MapsCtrl** is rebuilt from scratch as its own app: OpenStreetMap maps drawn with Mapsforge in MapsCtrl's own style, and offline routing with BRouter. Its listing now says GPL-3.0 and describes the new app. Version 0.3.0 installs as an update; maps from earlier versions need to be downloaded again.
- Store icons for every app are read from the usual `app/` folder again; the special case for MapsCtrl's old layout is gone.

## 2026-11-12 (later)

### New

- **Nine new apps** in the repo, each pinned to its own release signing key:
  - **CameraCtrl:** a private camera that saves RAW (DNG) on every lens your phone lets apps use, with pro controls and 4K video. No internet or location permission.
  - **GalleryCtrl:** a private, offline gallery with an encrypted vault and no trash bin.
  - **LauncherCtrl:** a minimal, private home screen with hidden apps, widgets and a list or paged app drawer.
  - **MapsCtrl:** private, offline maps and turn-by-turn navigation, without any Google or microG location library.
  - **ShutterCtrl:** a Wi-Fi remote and photo transfer for Canon cameras, with live view, an intervalometer and firmware transfer.
  - **SoundCtrl:** JBL headphones and speakers without the Harman account, including firmware updates for supported models.
  - **TalkCtrl:** Cardo intercom settings, FM radio, intercom and firmware updates, without the Cardo account.
  - **TapoCtrl:** Tapo plugs and bulbs on your home network, without TP-Link's cloud.
  - **WakeCtrl:** keeps the screen awake by hand, per app, while charging or with a Bluetooth device. No internet permission.
- The README lists all 38 apps.

## 2026-11-12

### New

- **LumenCtrl** is in the repo: a private, offline photo and video editor that works like a desktop raw editor, non-destructive and rendered live on the phone's GPU. Version 0.1.0 has light, curves, color, grading, effects, lens and detail tools, linear, radial and range masks, one-tap AI masks (subject, sky, people, skin, hair, clothes) and AI Denoise that run on the phone, heal and clone, crop, presets, HDR editing with Ultra HDR export and bracket merging, video looks and reels, and import straight from a camera over USB. It has no internet permission, and it's pinned to its own release signing key (fded53e2…47be81).
- The README's app list includes it, so it now lists all 29 apps in the repo.

## 2026-11-11

### Security

- **The tools that sign the repo are now pinned all the way down.** The job that builds and signs the repo index installs fdroidserver and qrcode with pip. Those two were already fixed to exact versions, but the 64 other packages they pull in were not, so pip took whatever version of each was newest at that moment, in the one job that holds the repo signing key. All 66 packages are now listed in `.github/fdroid-requirements.txt` with one exact version and PyPI's sha256 hashes, and pip installs with `--require-hashes`, which refuses any file that doesn't match. A tampered or hijacked release of one of those packages can no longer get into that job. `.github/fdroid-requirements.in` holds the two packages asked for; the lock file is regenerated from it when a version changes (the command is at the top of the lock file). Nothing changes in the repo or on the website.

## 2026-11-05

### Project

- **The workflows are audited.** A new check runs [zizmor](https://docs.zizmor.sh) on every workflow change, offline, with zizmor pinned by its PyPI hashes. Both workflows already start with no permissions and give each job only what it needs; the permissions now say why each one is there. Nothing changes in the repo or on the website.

### Fixed

- **The repo updates again after the GitHub security settings were tightened.** The repo now only lets GitHub Actions run when every action is pinned to an exact commit. The step that publishes the website used an older Pages action that pulled in another action by version name instead, so every update stopped before it started. It now uses the current Pages actions (upload-pages-artifact 5.0.0 and deploy-pages 5.0.1), which are pinned all the way down. Nothing changes in the repo or on the website.

### New

- **CallCtrl** is in the repo: an offline phone app that replaces your phone's dialer and call screen. Version 0.1.1 has the call screen (answer, decline with a text, mute, speaker and Bluetooth, hold, swap and conference calls), a keypad that searches your contacts as you type, Recents with a Missed filter, contacts with a number, missed call notifications, blocked numbers and two-SIM support. Calls still go through your phone's own telephony. It has no internet permission, and it's pinned to its own release signing key (80980445…c51c13).
- **ClockCtrl** is in the repo: an offline clock app with alarms that ring reliably (through Do Not Disturb, over the lock screen and after a restart), a world clock, several timers at once and a stopwatch with laps. Version 0.1.1 also takes "Set alarm" and "Set timer" from other apps and assistants. It has no internet permission, and it's pinned to its own release signing key (3531cfcd…3ede70).
- **ContactCtrl** is in the repo: an offline contacts app for the contacts on your phone and in your sync accounts (DAVx⁵, Exchange and others). Version 0.1.2 has fast search, adding and editing contacts with only the changed fields written back, favourites, .vcf import and export, and the contact pickers other apps use. It has no internet permission, and it's pinned to its own release signing key (b530d103…29b955).
- **DateCtrl** is in the repo: an offline calendar for the calendars on your phone and in your sync accounts. Version 0.1.1 has a month view, an agenda with search, repeating events, reminders with Snooze, calendars you can show, hide and add, and "Add to calendar" from other apps. It has no internet permission, and it's pinned to its own release signing key (49fe026b…4d5c07).
- **LijnCtrl** is in the repo: live De Lijn bus and tram departures for your stops, with your own free De Lijn API key. Version 0.15.4 has saved stops with live times, a departures widget, stop, trip and line pages, live vehicles on the map, bus alerts, trip guidance, disruptions and nearby stops, and a route planner with every Belgian operator. It only connects to De Lijn's API, OpenStreetMap for map tiles and, only if you turn it on, Transitous for route planning and address search. It's pinned to its own release signing key (fabac3f4…323e30).
- **MailCtrl** is in the repo: a private, Google-free email app for several accounts, talking straight to your own mail servers over IMAP and SMTP. Version 0.1.3 has a combined inbox, all your folders, safe mail reading with remote pictures blocked, writing with attachments, server-side search, swipe actions and new-mail notifications (instant with ntfy if you set it up). It works with Gmail and other providers through an app password, and with Proton Mail through hydroxide or Proton Mail Bridge. It only connects to your own mail servers, and it's pinned to its own release signing key (e80fb689…9f5065).
- **RecorderCtrl** is in the repo: an offline voice recorder that replaces your phone's recorder app. Version 0.1.1 records with a live level meter (also with the screen off), in AAC or Opus, keeps recordings in private storage until you share or save them, recovers cut-off recordings and has a player with speed control. It has no internet permission, and it's pinned to its own release signing key (5c67ddaa…ccb24f).
- **TextCtrl** is in the repo: an SMS and MMS app that becomes your phone's texting app. Version 0.6.4 has group chats, pictures and files, scheduled messages and undo send, reactions, spam and keyword filters, hidden chats, encrypted backup and restore, dual SIM and a recent chats widget. It has no internet permission: texts go out over the mobile network and picture messages through Android's own MMS service. It's pinned to its own release signing key (cf93cf96…f394b3).
- The README's app list includes all eight, so it now lists all 28 apps in the repo.

### Changed

- **Every app now needs Android 15 or newer.** Android 13 no longer gets security updates and Android 14's updates end in early 2027, so the Ctrl apps now support Android 15, 16 and 17 only. Each app's description in your F-Droid client says so. On an older phone the version you have keeps working, but your store won't offer it updates.
- **The landing page shows how many apps are in the repo.** The Apps heading has a badge with the number of apps, counted from the repo's signed index each time the page is rebuilt, so it's always the real number.
- **The repo's description** in your F-Droid client now mentions email, live De Lijn departures and the offline apps that replace your phone's dialer, texts, contacts, calendar, clock, recorder and calculator, not just apps for self-hosted servers.
- **The landing page and README say what each kind of app connects to:** apps for your own servers only talk to the servers you add (LijnCtrl to De Lijn's API), and the offline apps have no internet permission at all. The README also describes the app count on the landing page.

## 2026-11-03

### New

- **SumCtrl** is in the repo: an offline calculator, unit converter and work-tools app that replaces your phone's calculator. Version 0.1.0 has exact decimal maths with a live result, shop-style percentages, scientific keys, history, a unit converter with 13 categories, and VAT, discount, margin, instalment and percentage tools. It has no internet permission, and it's pinned to its own release signing key (a8e6376f…54a809). The README's app list includes it.

### Changed

- **The Matrix chat app is now ChatCtrl.** It's in the repo as a new app, with its own app ID (`com.vknxworks.chatctrl`) and its own release signing key (9ee0fc5f…929aba), pinned like every other app. If you used the chat app before, install **ChatCtrl**, sign in again and verify the new session with your recovery key; the earlier install no longer gets updates from this repo.
- **SynapseCtrl's listing** says to chat with ChatCtrl or another Matrix app, and the README's app list links to ChatCtrl.

## 2026-11-02

### Changed

- **Every app's listing is up to date.** Each description was checked against that app's README and code:
  - Every listing now says it needs Android 13 or newer on a 64-bit ARM phone.
  - **TrueCtrl** now describes the full app, not just monitoring: datasets, snapshots and protection tasks, SMB and NFS shares, apps, the shell, notifications, widgets and the tile, and the app lock. Its summary is now "Monitor and manage your TrueNAS server from your phone".
  - **ArrCtrl** now mentions Lidarr. **ProxCtrl**'s app-lock line now describes its own PIN with optional fingerprint.
  - **BeamCtrl** and **FilesCtrl** no longer mention theme options that were replaced by the Signal look.
  - Missing features were added to most other listings, and server requirements were added where they were missing (AdGuard Home, Memos, Immich, Synapse, OpenWrt with LuCI).
- **Every listing says how the app is made:** a one-person project by VoidedKN0X, much of it written with the help of AI (Claude), and every release built from the public code by GitHub Actions and signed with the same key.

### New

- **"Why you can trust these apps" on the repo page:** open source, built in the open, every APK checked against its app's signing key, the repo's signing fingerprint shown in full, Google-free and telemetry-free, and honest about AI use.
- **Help when the Add button does nothing** on the repo page: where to paste the repo address by hand.
- **README:** "New to F-Droid?" step-by-step instructions and a "Can I trust it?" section.
- **SECURITY.md:** how to report a problem with the repo or an app privately, and how the repo is protected.

## 2026-10-31 (later)

### Changed

- **RideCtrl** listing: describes the complete app from version 0.2.0 (garage, fuel log and premix calculator, maintenance and reminders, parts, mods, specs, temperature log, costs, backup, widget and shortcuts) and its two permissions; no longer marked as early development.

## 2026-10-31

### Changed

- **SynapseCtrl's listing is no longer "in early development"**: it now lists the Overview with health checks, users, invites, rooms, media cleanup, reports, federation, server notices, notifications, the widget and the app shortcuts, which arrived in SynapseCtrl 1.0.0.

### New

- **SynapseCtrl** is in the repo: administer your self-hosted Matrix Synapse server from your phone. Version 0.1.0 signs in with an admin account (password or access token), checks admin access and shows the Synapse version; users, invites, rooms, media, reports and health checks arrive with the next releases. It's in early development, so new parts arrive with each release.
- It's pinned to its own release signing key like every other app, and the repo's README lists it.
- **RideCtrl** is in the repo: an offline maintenance, fuel and mod log for your scooter, motorbike or car. Version 0.1.0 is the app's foundation (look, app lock, privacy switches and units); vehicles, the fuel log and premix calculator, maintenance, parts and mods, temperature log, costs and backup arrive with the next releases. It has no internet permission, and it's pinned to its own release signing key (d545bfb0…4573b8).

## 2026-10-31

### New

- **WrtCtrl** is in the repo: manage your OpenWrt router from your phone (overview with live WAN throughput, every device on your network with static leases, blocking and Wake-on-LAN, Wi-Fi and guest Wi-Fi, DHCP, port forwards, interfaces, services, package updates, logs, backups and reboot), with every risky change applied with OpenWrt's rollback. It's pinned to its own release signing key like every other app, and the repo's README lists it. It appears in the repo as soon as its first signed release is published.

### Fixed

- **The repo updates again.** WrtCtrl's listing had a colon in its one-line summary that the F-Droid tools read as a new field, so the repo update stopped with "could not parse" and no app in the repo was updated until this fix. The summary is now written without it.

## 2026-10-21

### Changed

- **AdCtrl's listing is no longer "in early development"**: it now lists the home screen widget, the app shortcuts (Pause protection, Query log, Search the query log, Blocked queries), notifications from its background checks and the app lock, which arrived in AdCtrl 0.9.0.
- **ChatCtrl's listing mentions calls**: voice and video calls through your own server (MatrixRTC/Element Call), which work with Element X and Element Web.

### New

- **AdCtrl** is in the repo: control your AdGuard Home DNS server from your phone (overview and pause, live query log with one-tap block/unblock, filters and rules, clients, Quick Settings tile). It's in early development, so new parts arrive with each release.
- **MemoCtrl** is in the repo: your self-hosted Memos on your phone, with offline sync, a full editor, widgets and an app lock.
- Both are pinned to their own release signing keys like every other app, and the repo's README lists them.

## 2026-10-20

### Changed

- **Every listing says the app is Google-free and de-Googled**, and works the same on de-Googled phones such as GrapheneOS, CalyxOS, /e/OS and LineageOS without Google apps. The repo's README says the same.
- **ArrCtrl, ProxCtrl and ChatCtrl's listings say push notifications come through ntfy**, with the app's own background checks as a fallback (they no longer mention UnifiedPush or other push apps). PaperCtrl's says Paperless pushes come through ntfy.
- **Every listing says the app is telemetry-free.** The Ctrl apps no longer have optional usage stats, so the line about them is replaced by: no analytics, crash reporting, usage stats or tracking of any kind. BeamCtrl's listing also says it has no internet permission at all. The repo's README says the same.
- **Link preview image** for the repo in `assets/social-preview.png`, with the CtrlF-Droid icon, "Every Ctrl app in one F-Droid repo, with automatic updates" and Google-free, Telemetry-free, GPL-3.0 and F-Droid tags, for when the repo is shared on Reddit, Discord or elsewhere.

## 2026-10-19

### Changed

- **ProxCtrl's listing covers the finished app** (ProxCtrl 1.0.0): the Storage, Tasks and Node tabs, editing guest resources, growing disks, clones and templates, home screen widgets and the Quick Settings tile, and the app lock and typed confirmations, which are in the app now.
- **ImmichCtrl no longer has a "Non-free dependency" mark.** ImmichCtrl 0.3.0 removed Google Cast, so the app no longer contains any Google Play services code. Its listing no longer mentions casting, and says you choose its home or public address yourself.
- **NaviCtrl's listing mentions its new Playlists tab** (NaviCtrl 0.2.0). Internet radio was removed from the app and was never in the listing.
- **PrintCtrl's listing says you pick which of a server's two addresses is used** (PrintCtrl 0.5.0 no longer switches by itself).
- **Every listing says the app is Google-free**: no Google Play services and no Google libraries that contact Google. The apps no longer ask Google Play services for an emoji font either.

### Changed

- **Store listings match the apps as they are today.** Every app's summary and feature list was rewritten from its up-to-date README, so the repo only lists features that are in the current version. Features still being built (for example ProxCtrl's Storage, Tasks and Node tabs, or TrueCtrl's datasets and sharing) are no longer listed, and newer ones are (PaperCtrl's scanner and documents, ProxCtrl's snapshots and backups, TrueCtrl's pools, scrubs and disks, and more).
- **BeamCtrl's summary says it "works offline"** instead of "fully offline", since its optional usage stats can go online if you opt in.
- **ImmichCtrl is marked "Non-free dependency".** Casting to a TV uses Google Play services (Google Cast). It only starts when you tap the Cast button, but F-Droid clients now show this before you install.

### Changed

- **Every app's description now says it has optional usage stats.** All 14 Ctrl apps can send anonymous usage stats, but only if you opt in. Each store listing now says so up front, so you know before installing (this matters most for BeamCtrl, which otherwise never uses the internet).
- **Descriptions only promise security features the apps have.** PaperCtrl's listing no longer mentions an app lock, and ProxCtrl's and TrueCtrl's no longer mention typed confirmations or a fingerprint lock, because those aren't in the apps yet. ProxCtrl and TrueCtrl now describe their read-only mode, which blocks every change, and their screenshot protection.

### New

- **ArrCtrl, PaperCtrl, ProxCtrl and TrueCtrl join the repo**, so all 14 Ctrl apps are now in one place:
  - **ArrCtrl**: Radarr, Sonarr, Prowlarr, Bazarr, qBittorrent, autobrr and Cleanuparr in one app
  - **PaperCtrl**: scan paper into Paperless-ngx and browse your documents
  - **ProxCtrl**: manage your Proxmox VE server
  - **TrueCtrl**: monitor and manage your TrueNAS server
- Each new app's release signing certificate is pinned in its listing like every other app's, so only APKs signed with that app's own release key are accepted. All four certificates were checked: they're VKNXWorks release keys, not debug keys.
- The repo description now mentions Paperless-ngx, Proxmox VE, TrueNAS and the *arr apps, and the README's app table lists all 14 apps.

### New

- **PrintCtrl** joins the repo: Bambu Lab printers through Bambuddy, and Spoolman spools. Its release signing certificate is pinned in its listing like every other app's, so only APKs signed with PrintCtrl's own release key are accepted.
- The repo description now mentions Bambuddy and Spoolman.

## 2026-10-18

### Security

- **Every APK's signature is now cryptographically verified before it can enter the repo.** Until now the repo's own check only read which certificate an APK claimed to be signed with and left the actual signature check to `fdroid update`. If the Android SDK's `apksigner` was ever missing on the build machine, `fdroid update` would quietly fall back to `jarsigner`, which only checks old-style v1 signatures, so an APK carrying a copy of an app's certificate next to a forged signature could have slipped through. Now each APK goes through Google's `apksigner verify` (every v1/v2/v3/v3.1 signature and v3 key-rotation history), it must have a valid v2 or v3 signature, and every signer `apksigner` verified must be the app's pinned release key. Any failure stops the run before the repo is signed, and the current repo stays live.
- **The run stops if `apksigner` can't be found**, instead of letting `fdroid update` fall back to `jarsigner`. It uses `apksigner` from build-tools 34 or newer (33.x is skipped because it passes some invalid v3 signatures), and `fdroid update` uses the same one.
- **Ambiguous or malformed APKs are refused.** The independent certificate reader now rejects APKs whose signing block contains the same signature block twice (different tools would read different copies), finds the ZIP end record the same way Android does so a fake one hidden in the ZIP comment can't redirect it, refuses ZIP64 and multi-disk archives, and checks that the central directory ends exactly where the ZIP end record starts.
- **Both checks must agree.** An APK is only added if every certificate found by the independent reader *and* every signer verified by `apksigner` is in the app's `AllowedAPKSigningKeys`.
- **Built-in self-test on every run.** Before the signing key is touched, the workflow feeds forged copies of a real release APK (one changed byte, signing block removed, duplicated signing block entry, fake ZIP end record) through the same checks, and stops unless every forgery is rejected.
- **An empty repo is never published.** If no APK could be downloaded (for example during a GitHub outage), the run now fails and the current repo stays live, instead of publishing an index with no apps in it.

## 2026-10-17

### Security

- Each app's release signing certificate is pinned in its listing (`AllowedAPKSigningKeys`). Every downloaded APK must have a v2/v3 signature from that certificate, and its package must have a listing whose source code link is the GitHub repo it was downloaded from, so one app's release can't publish an APK for another app. Any failed check stops the run before anything is signed or published.
- APKs are saved as `<package>_<versionCode>.apk` instead of the name of the release file.
- Release notes shown as "What's new" are cleaned: HTML, links, control characters and invisible text-direction characters are removed and the length is capped.
- The repo signing key's password and alias are read from GitHub secrets/variables through the environment and are never written to disk or put on a command line. The keystore file is written with private permissions and always deleted at the end of the run.
- Workflows pin every GitHub Action to an exact commit, get no permissions by default (only the deploy job can publish to GitHub Pages), don't keep the GitHub token in the checkout, pin the F-Droid tools (fdroidserver 2.4.5) and validate every line of `apps.txt`.
- App icons are rendered with escaped attributes and plain hex colours only, and the landing page only links to `https://` source code pages.
