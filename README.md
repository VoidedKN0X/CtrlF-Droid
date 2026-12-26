# CtrlF-Droid

**The VKNXWorks Ctrl series in one F-Droid repo.**

Add this repo to F-Droid, Droid-ify or Neo Store and get every Ctrl app with automatic updates.

Every Ctrl app is **Google-free, de-Googled** and **telemetry-free**: no Google Play services, Firebase or other Google services, no analytics, no crash reporting, no usage stats. They work the same on de-Googled phones (GrapheneOS, CalyxOS, /e/OS, LineageOS without Google apps). The apps for your own servers (Home Assistant, Bitwarden / Vaultwarden, Immich, Jellyfin and the others) only talk to the servers you add (LijnCtrl talks to De Lijn's API with your own key), the offline apps (phone, texts, contacts, calendar, clock, recorder, calculator, photo and video editor, camera, gallery, document and e-book viewer, keep-awake, vehicle log, phone tests, two-factor codes and TV remote) have no internet permission at all, the apps for your own devices (Tapo plugs, Canon cameras, Cardo intercoms, JBL audio, and your computers and nearby devices with KDE Connect and LocalSend) only talk to those devices on your network or over Bluetooth, apart from one anonymous firmware check where noted, the apps for online services (AI chat with your own keys, Discord, Fluxer, Reddit, YouTube, weather, and waste collection in Belgium) only talk to the services they are for and the few extras their README names (such as SponsorBlock for TubeCtrl), the video and music player only goes online for the streams you open, MapsCtrl only goes online for the map, routing and elevation downloads you choose and, when you pick Transit, for public transport routes from Transitous, and apps with push notifications use your own ntfy server.

👉 **[Add the repo](https://voidedkn0x.github.io/CtrlF-Droid/)** (open on your phone, or scan the QR code there)

## New to F-Droid?

F-Droid is an app store for free and open-source Android apps. You don't need a Google account.

1. Install [F-Droid](https://f-droid.org), [Droid-ify](https://github.com/Droid-ify/client) or [Neo Store](https://github.com/NeoApplications/Neo-Store) on your phone. Android will ask you to allow installing apps from your browser; that's normal.
2. On your phone, open the [CtrlF-Droid page](https://voidedkn0x.github.io/CtrlF-Droid/) and tap **Add to F-Droid**. Your store app opens and asks to add the repo; confirm.
3. Nothing happened? In your store app, go to **Settings › Repositories**, tap **+**, and paste the repo address shown on that page.
4. The Ctrl apps now show up in your store. Install the ones you want; updates arrive automatically.

## Can I trust it?

- **Open source.** Every app's full code is public on GitHub under the GPL-3.0 licence.
- **Built in the open.** Each app's releases are built from that public code by GitHub Actions, not on a personal computer, and signed with that app's own release key.
- **Checked before publishing.** This repo pins every app to its release signing key. An APK signed by any other key, or an APK that doesn't belong to the repo it came from, is refused and nothing is published (details in [How it works](#how-it-works)).
- **Signed repo.** The repo index is signed with the CtrlF-Droid key. Your store app checks it against the fingerprint in the address on the [CtrlF-Droid page](https://voidedkn0x.github.io/CtrlF-Droid/), so nobody can quietly swap the apps. The fingerprint is always:

  `CC7C475EAC66B2B0A1214A3F8CA534F85A3CFC49CC2A148B151D6A7BD1A36F29`

  The update run is pinned to it too: if the signing key it is given has any other fingerprint, it stops before signing and nothing is published.
- **Honest about how it's made.** The Ctrl series is a one-person project by VoidedKN0X (VKNXWorks). Much of the code is written with the help of AI (Claude, by Anthropic). I decide what each app does, review the changes and use the apps myself. Every app has a changelog, and a **Security** tab where problems can be reported privately.

## Apps

| App | What it's for |
| --- | --- |
| [AdCtrl](https://github.com/VoidedKN0X/AdCtrl) | Control your AdGuard Home DNS server |
| [ArrCtrl](https://github.com/VoidedKN0X/ArrCtrl) | Radarr, Sonarr, Prowlarr, Bazarr, qBittorrent, autobrr and Cleanuparr in one app |
| [AskCtrl](https://github.com/VoidedKN0X/AskCtrl) | Chat with Claude, OpenAI and your own AI servers, with your own keys |
| [AuthCtrl](https://github.com/VoidedKN0X/AuthCtrl) | Offline two-factor authenticator with an encrypted vault |
| [BeamCtrl](https://github.com/VoidedKN0X/BeamCtrl) | TV remote for phones with an IR blaster |
| [BinCtrl](https://github.com/VoidedKN0X/BinCtrl) | Waste collection calendar for Belgium, with reminders |
| [CallCtrl](https://github.com/VoidedKN0X/CallCtrl) | Phone app: dialer, call history and in-call screen |
| [CameraCtrl](https://github.com/VoidedKN0X/CameraCtrl) | Private camera with RAW (DNG) on every lens |
| [ChatCtrl](https://github.com/VoidedKN0X/ChatCtrl) | Matrix chat client for matrix.org and self-hosted Synapse |
| [ClockCtrl](https://github.com/VoidedKN0X/ClockCtrl) | Alarms, timers, stopwatch and world clock |
| [ContactCtrl](https://github.com/VoidedKN0X/ContactCtrl) | Contacts: browse, edit, import and export |
| [CordCtrl](https://github.com/VoidedKN0X/CordCtrl) | Unofficial, native Discord client |
| [CraftyCtrl](https://github.com/VoidedKN0X/CraftyCtrl) | Manage Minecraft servers on Crafty Controller |
| [DateCtrl](https://github.com/VoidedKN0X/DateCtrl) | Calendar for the calendars on your phone and your accounts |
| [DiagCtrl](https://github.com/VoidedKN0X/DiagCtrl) | Offline phone tests and reports |
| [DocCtrl](https://github.com/VoidedKN0X/DocCtrl) | Private, offline viewer for PDFs, e-books and comics |
| [FilesCtrl](https://github.com/VoidedKN0X/FilesCtrl) | File manager with NFS, SMB, SFTP, FTP and WebDAV |
| [FluxCtrl](https://github.com/VoidedKN0X/FluxCtrl) | Native Fluxer chat client with voice and video calls |
| [FrigateCtrl](https://github.com/VoidedKN0X/FrigateCtrl) | Watch and review your Frigate NVR cameras |
| [GalleryCtrl](https://github.com/VoidedKN0X/GalleryCtrl) | Private, offline gallery with an encrypted vault |
| [HomeCtrl](https://github.com/VoidedKN0X/HomeCtrl) | Your whole Home Assistant in a native app |
| [ImmichCtrl](https://github.com/VoidedKN0X/ImmichCtrl) | Photos and backup for your Immich server |
| [JellyCtrl](https://github.com/VoidedKN0X/JellyCtrl) | Movies, shows, music and Live TV from Jellyfin |
| [LijnCtrl](https://github.com/VoidedKN0X/LijnCtrl) | Live De Lijn bus and tram departures |
| [LinkCtrl](https://github.com/VoidedKN0X/LinkCtrl) | Connect your phone and computer (KDE Connect) |
| [LumenCtrl](https://github.com/VoidedKN0X/LumenCtrl) | Private, offline photo and video editor |
| [MailCtrl](https://github.com/VoidedKN0X/MailCtrl) | Email for Gmail and Proton Mail |
| [MapsCtrl](https://github.com/VoidedKN0X/MapsCtrl) | Private, offline maps and navigation |
| [MemoCtrl](https://github.com/VoidedKN0X/MemoCtrl) | Notes on your Memos server |
| [NaviCtrl](https://github.com/VoidedKN0X/NaviCtrl) | Music player for Navidrome servers |
| [PaperCtrl](https://github.com/VoidedKN0X/PaperCtrl) | Scan and browse documents on Paperless-ngx |
| [PrintCtrl](https://github.com/VoidedKN0X/PrintCtrl) | Bambu Lab printers through Bambuddy, and Spoolman spools |
| [ProxCtrl](https://github.com/VoidedKN0X/ProxCtrl) | Manage your Proxmox VE server |
| [RecorderCtrl](https://github.com/VoidedKN0X/RecorderCtrl) | Private, offline voice recorder |
| [ReelCtrl](https://github.com/VoidedKN0X/ReelCtrl) | Video and music player for the files on your phone and network streams |
| [RideCtrl](https://github.com/VoidedKN0X/RideCtrl) | Offline maintenance, fuel and mod log for your vehicles |
| [SeerrCtrl](https://github.com/VoidedKN0X/SeerrCtrl) | Request movies and shows on Seerr / Jellyseerr |
| [SendCtrl](https://github.com/VoidedKN0X/SendCtrl) | Send files and text to nearby devices with LocalSend |
| [ShutterCtrl](https://github.com/VoidedKN0X/ShutterCtrl) | Remote control and photo transfer for Canon cameras |
| [SkyCtrl](https://github.com/VoidedKN0X/SkyCtrl) | Weather, air quality, pollen and warnings for your places |
| [SoundCtrl](https://github.com/VoidedKN0X/SoundCtrl) | JBL headphones and speakers, without the account |
| [SumCtrl](https://github.com/VoidedKN0X/SumCtrl) | Offline calculator, unit converter and work tools |
| [SynapseCtrl](https://github.com/VoidedKN0X/SynapseCtrl) | Administer your Matrix Synapse server |
| [TalkCtrl](https://github.com/VoidedKN0X/TalkCtrl) | Cardo intercom settings, radio and updates |
| [TapoCtrl](https://github.com/VoidedKN0X/TapoCtrl) | Tapo plugs, bulbs and cameras on your home network |
| [TextCtrl](https://github.com/VoidedKN0X/TextCtrl) | Private SMS and MMS messaging |
| [TrueCtrl](https://github.com/VoidedKN0X/TrueCtrl) | Monitor and manage your TrueNAS server |
| [TubeCtrl](https://github.com/VoidedKN0X/TubeCtrl) | YouTube without ads, with SponsorBlock, Return YouTube Dislike and DeArrow |
| [VaultCtrl](https://github.com/VoidedKN0X/VaultCtrl) | Bitwarden and Vaultwarden password manager |
| [WakeCtrl](https://github.com/VoidedKN0X/WakeCtrl) | Keep the screen awake, per app or while charging |
| [WrtCtrl](https://github.com/VoidedKN0X/WrtCtrl) | Manage your OpenWrt router |

## How it works

Every 3 hours (and on every push), a GitHub Actions workflow:

1. Reads [`apps.txt`](apps.txt) and every listing in `metadata/`, and stops straight away if one of them has a mistake in it.
2. Downloads the latest release APK of each app listed in `apps.txt`, plus the APKs of the two releases before it, so each app can be rolled back a version or two. Each version's release notes become its "What's new". If GitHub doesn't answer or a download breaks off, it tries again a few times and then stops; an app is only skipped when it has no release, or no APK in its latest release. If the APKs together would get near GitHub Pages' 1 GB limit, the oldest rollback copies are left out first; the latest version of an app never is.
3. Checks every APK before it goes in, the rollback copies included: it must match the SHA-256 GitHub lists for the release file, its package must belong to the repo it came from, a rollback copy must be an older version than the latest, and its signature must verify with Google's `apksigner` and come from that app's own release key (pinned in `AllowedAPKSigningKeys`). A built-in self-test checks that forged APKs are rejected. If any check fails, nothing is published and the current repo stays live.
4. Compares the apps it has with the repo that is live right now, once before signing and once on the finished index. If an app that is live and still in `apps.txt` would be missing, nothing is published and the current repo stays live.
5. Runs `fdroid update` from the official [F-Droid tools](https://gitlab.com/fdroid/fdroidserver) to build and sign the repo index.
6. Publishes the repo and the website to GitHub Pages, all built from the signed index:
   - the [landing page](https://voidedkn0x.github.io/CtrlF-Droid/) with every app and when the repo was last updated,
   - a page per app with its description, screenshots (once added), a plain-language summary of its permissions and every version in the repo,
   - a [verification page](https://voidedkn0x.github.io/CtrlF-Droid/verify.html) with each APK's SHA-256, signing certificate, GitHub release and build attestation, and how to check them yourself,
   - an [Atom feed](https://voidedkn0x.github.io/CtrlF-Droid/feed.xml) of new versions, for any feed reader.

The APKs are the same signed builds as on each app's Releases page.

## Maintaining

- **Add an app:** add its `owner/repo` to `apps.txt` and a store listing in `metadata/<package name>.yml`, including `Name`, `SourceCode: https://github.com/<owner>/<repo>` and `AllowedAPKSigningKeys` with the SHA-256 of the app's release certificate (`python scripts/apk_signers.py <app>.apk` prints it). The listing text goes in its own files, next to the `.yml` (see below).
- **Listing text and languages:** each app's one-line summary and its description live in `metadata/<package name>/en-US/summary.txt` and `description.txt` (English, which every phone falls back to), and the Dutch, French and German ones in `metadata/<package name>/nl/`, `fr/` and `de/`. F-Droid, Droid-ify and Neo Store show the listing in the phone's language. A summary is one line of at most 80 characters, a description at most 4000. Keep `Summary` and `Description` out of the `.yml`: F-Droid would show those to every phone and hide the translations, so the update run refuses them. Another language is just another folder (`es`, `pt-BR` ...). An app without a Dutch, French or German listing shows in English in that language, with a warning in the run.
- **Screenshots:** put real screenshots taken from the app in `metadata/<package name>/en-US/phoneScreenshots/`, named `01.png`, `02.png` and so on (they show in that order; PNG or JPEG, at most 4 MB each and 12 per app). Phones in every language get these unless a language has its own `phoneScreenshots/` folder. `tenInchScreenshots/` and `sevenInchScreenshots/` work the same for tablets. F-Droid strips the picture's metadata when it publishes it. The update run refuses a file that isn't a real PNG or JPEG.
- **Remove an app:** take its line out of `apps.txt` (and delete its listing in `metadata/` if you like). An app that is still in `apps.txt` but has lost its release or its APK stops the update run on purpose, so it can't quietly vanish from the repo.
- **An app's signing key changed:** the update run fails on purpose. Put the new SHA-256 in that app's `AllowedAPKSigningKeys`.
- **Update now:** Actions → *Update F-Droid repo* → *Run workflow*.
- **Signing:** the repo index is signed with the key in the `REPO_KEYSTORE_BASE64` and `REPO_KEYSTORE_PASSWORD` secrets and the `REPO_KEY_ALIAS` variable. They belong in the `repo-signing` environment (Settings → Environments), whose deployment branches are limited to `main`, so a workflow run from any other branch can't read them; the update run's build job uses that environment. Never change this key, or users have to re-add the repo. Its fingerprint (`CC7C475EAC66B2B0A1214A3F8CA534F85A3CFC49CC2A148B151D6A7BD1A36F29`) is pinned in `EXPECTED_REPO_FINGERPRINT` in `.github/workflows/update-repo.yml`; the run refuses to sign with any other key, checks the live repo against that value, and checks that this README and SECURITY.md show the same value.
- **Store icons:** *Render app icons* (weekly, and on changes to `apps.txt` or the renderer) draws each app's adaptive launcher icon (its tile plus the drawn object, from vector XML or the highest-density PNG/WebP, light theme) as a 512px `metadata/<package>/en-US/icon.png`. It does that in a job without any token rights; a second job checks that it only got 512x512 PNGs at those paths for apps listed here, commits the changed ones and starts *Update F-Droid repo*.
- **First publish:** if nothing has ever been published (or the Pages site was deleted), the check for disappearing apps can't read a live index and stops the run. Start *Update F-Droid repo* by hand with **First publish** switched on; only that run accepts a missing live index. A scheduled or push run never does, so a briefly missing or misconfigured Pages site can't switch the check off.
- **Scripts tests:** `python -m unittest discover -s tests` (the update run runs them too).
- **After every publish** the run checks the live repo the way a store app would: it downloads the signed index from GitHub Pages, checks its signature and fingerprint with the F-Droid tools, waits until it is the index it just signed, and checks that every app is in it and every file it lists is served. A failure there turns the run red even though the publish went through.

### Mirror

A mirror is a second address serving an exact copy of the signed repo. Store apps use it when GitHub Pages can't be reached, and because the index and every APK are checked against the CtrlF-Droid key and the hashes in the index, a mirror can't change anything. The mirror only needs a server you control; it pulls the repo itself, so it needs no GitHub access and no signing key.

1. **On the server** (any Linux machine with Python 3 and Java, which the F-Droid tools use to check the index signature): install Java (`sudo apt install default-jdk-headless`), then the F-Droid tools in their own folder with the same pinned versions the workflow uses: `python3 -m venv ~/ctrlf-mirror && ~/ctrlf-mirror/bin/pip install --require-hashes -r fdroid-requirements.txt` (copy [`.github/fdroid-requirements.txt`](.github/fdroid-requirements.txt) and [`scripts/mirror_sync.py`](scripts/mirror_sync.py) from this repo).
2. **Sync it once, then every hour** (for example with cron): `~/ctrlf-mirror/bin/python mirror_sync.py "https://voidedkn0x.github.io/CtrlF-Droid/repo?fingerprint=<fingerprint>" /srv/ctrlf-droid`, with the fingerprint from [fingerprint.txt](https://voidedkn0x.github.io/CtrlF-Droid/fingerprint.txt). It checks the index signature, then the SHA-256 of every file, and only then swaps the new copy into `/srv/ctrlf-droid/repo`; if anything is wrong, the mirror keeps its last good copy. The whole repo is about 900 MB.
3. **Serve `/srv/ctrlf-droid` over HTTPS** with a real certificate, at an address whose path ends in `/fdroid`, so the repo is at `https://<your host>/fdroid/repo/` (F-Droid expects that layout for mirrors). For example in nginx: `location /fdroid/ { alias /srv/ctrlf-droid/; }`.
4. **Check it** from any machine: `python mirror_sync.py --check "https://<your host>/fdroid/repo?fingerprint=<fingerprint>"`.
5. **List it in the repo:** create `config/mirrors.yml` in this repo with one line, `- https://<your host>/fdroid`, and push. The next run puts the mirror in the signed index (store apps pick it up on their next refresh) and from then on checks it after every publish, as a warning only, since the mirror syncs on its own schedule. To stop using a mirror, delete the line (or the file); keep the mirror running for a few days after that, until store apps have refreshed.

## Privacy

- **The website** has no scripts, cookies, analytics or trackers, and its pages load their pictures and styles from the same address only.
- **GitHub hosts it.** The website, the repo index and the APKs are on GitHub Pages, so GitHub sees the IP address of whoever opens a page, refreshes the repo or downloads an app, and which file was asked for. What GitHub does with that is in its [privacy statement](https://docs.github.com/en/site-policy/privacy-policies/github-general-privacy-statement).
- **No accounts.** You don't sign in to use this repo, and nothing in the update run counts or stores who uses it.
- **Your store app** decides how often it asks the repo for updates. What each Ctrl app itself connects to is in the Privacy section of that app's README.

## Security

Found a security problem in this repo? Please don't open a public issue: [report it privately](https://github.com/VoidedKN0X/CtrlF-Droid/security/advisories/new). For a problem in one of the apps, use that app's own repo. [SECURITY.md](SECURITY.md) says what counts and how the repo is protected.

## Support

The Ctrl apps are free and open source. If they're useful to you, you can [support development on GitHub Sponsors](https://github.com/sponsors/VoidedKN0X).

A problem with an app? Open an issue in that app's repo.

The Ctrl apps are independent and aren't made by or affiliated with the projects whose servers they connect to.
