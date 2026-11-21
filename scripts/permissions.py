"""Plain-language names for the Android permissions in an APK, for the website.

The permission list itself always comes from the signed repo index, which
`fdroid update` reads out of each APK's manifest; nothing here adds or hides a
permission. Each permission is put in one of three groups:

  ask      Android asks you before the app can use it (runtime permissions)
  special  you have to switch it on yourself in Android's settings
  install  granted when the app is installed (normal permissions)

A permission this file doesn't know is shown under its own name in "install"
with a note, so a new permission is never left out.
"""

ASK, SPECIAL, INSTALL = "ask", "special", "install"
GROUP_TITLES = {
    ASK: "Asks you first",
    SPECIAL: "Only if you switch it on in Android's settings",
    INSTALL: "Allowed when installed",
}

P = "android.permission."
LABELS = {
    # Asked at runtime
    P + "ACCESS_FINE_LOCATION": (ASK, "Precise location"),
    P + "ACCESS_COARSE_LOCATION": (ASK, "Approximate location"),
    P + "ACCESS_BACKGROUND_LOCATION": (ASK, "Location while the app is closed"),
    P + "ACCESS_MEDIA_LOCATION": (ASK, "Read the location stored in photos"),
    P + "CAMERA": (ASK, "Camera"),
    P + "RECORD_AUDIO": (ASK, "Microphone"),
    P + "READ_CONTACTS": (ASK, "Read your contacts"),
    P + "WRITE_CONTACTS": (ASK, "Change your contacts"),
    P + "READ_CALENDAR": (ASK, "Read your calendar"),
    P + "WRITE_CALENDAR": (ASK, "Change your calendar"),
    P + "READ_CALL_LOG": (ASK, "Read your call history"),
    P + "WRITE_CALL_LOG": (ASK, "Change your call history"),
    P + "READ_PHONE_STATE": (ASK, "Phone status and SIM cards"),
    P + "READ_PHONE_NUMBERS": (ASK, "Your own phone numbers"),
    P + "CALL_PHONE": (ASK, "Call phone numbers directly"),
    P + "ANSWER_PHONE_CALLS": (ASK, "Answer phone calls"),
    P + "SEND_SMS": (ASK, "Send text messages"),
    P + "RECEIVE_SMS": (ASK, "Receive text messages"),
    P + "READ_SMS": (ASK, "Read your text messages"),
    P + "RECEIVE_MMS": (ASK, "Receive picture messages"),
    P + "RECEIVE_WAP_PUSH": (ASK, "Receive picture message notices (WAP push)"),
    P + "READ_MEDIA_IMAGES": (ASK, "Photos on the phone"),
    P + "READ_MEDIA_VIDEO": (ASK, "Videos on the phone"),
    P + "READ_MEDIA_AUDIO": (ASK, "Music and audio on the phone"),
    P + "READ_MEDIA_VISUAL_USER_SELECTED": (ASK, "Only the photos and videos you pick"),
    P + "READ_EXTERNAL_STORAGE": (ASK, "Read shared storage"),
    P + "WRITE_EXTERNAL_STORAGE": (ASK, "Write to shared storage"),
    P + "BLUETOOTH_CONNECT": (ASK, "Connect to paired Bluetooth devices"),
    P + "BLUETOOTH_SCAN": (ASK, "Find nearby Bluetooth devices"),
    P + "BLUETOOTH_ADVERTISE": (ASK, "Be visible to nearby Bluetooth devices"),
    P + "NEARBY_WIFI_DEVICES": (ASK, "Find nearby Wi-Fi devices"),
    P + "POST_NOTIFICATIONS": (ASK, "Show notifications"),
    P + "BODY_SENSORS": (ASK, "Body sensors"),
    P + "ACTIVITY_RECOGNITION": (ASK, "Physical activity"),
    P + "UWB_RANGING": (ASK, "Nearby ultra-wideband devices"),
    P + "ACCESS_LOCAL_NETWORK": (ASK, "Devices on your local network"),
    # Special access, switched on in Settings
    P + "MANAGE_EXTERNAL_STORAGE": (SPECIAL, "All files access"),
    P + "PACKAGE_USAGE_STATS": (SPECIAL, "Usage access (which app is open)"),
    P + "WRITE_SETTINGS": (SPECIAL, "Change system settings"),
    P + "SYSTEM_ALERT_WINDOW": (SPECIAL, "Display over other apps"),
    P + "REQUEST_INSTALL_PACKAGES": (SPECIAL, "Install apps"),
    P + "SCHEDULE_EXACT_ALARM": (SPECIAL, "Alarms at an exact time"),
    P + "USE_FULL_SCREEN_INTENT": (SPECIAL, "Full-screen alerts (calls, alarms)"),
    P + "REQUEST_IGNORE_BATTERY_OPTIMIZATIONS": (SPECIAL, "Ask to run without battery optimisation"),
    P + "ACCESS_NOTIFICATION_POLICY": (SPECIAL, "Do Not Disturb access"),
    P + "MANAGE_OWN_CALLS": (INSTALL, "Handle its own calls through Android's call system"),
    # Normal, granted at install
    P + "INTERNET": (INSTALL, "Full internet access"),
    P + "ACCESS_NETWORK_STATE": (INSTALL, "See network connections"),
    P + "ACCESS_WIFI_STATE": (INSTALL, "See Wi-Fi connections"),
    P + "CHANGE_NETWORK_STATE": (INSTALL, "Change network connectivity"),
    P + "CHANGE_WIFI_STATE": (INSTALL, "Connect to and disconnect from Wi-Fi"),
    P + "CHANGE_WIFI_MULTICAST_STATE": (INSTALL, "Receive Wi-Fi multicast (find devices on your network)"),
    P + "USE_BIOMETRIC": (INSTALL, "Use fingerprint or face unlock"),
    P + "USE_FINGERPRINT": (INSTALL, "Use fingerprint unlock (older Android)"),
    P + "HIDE_OVERLAY_WINDOWS": (INSTALL, "Hide other apps' overlays on its screens (anti-tapjacking)"),
    P + "FOREGROUND_SERVICE": (INSTALL, "Keep running in the foreground, with a notification"),
    P + "FOREGROUND_SERVICE_DATA_SYNC": (INSTALL, "Foreground service: data transfer"),
    P + "FOREGROUND_SERVICE_SPECIAL_USE": (INSTALL, "Foreground service: special use"),
    P + "FOREGROUND_SERVICE_MEDIA_PLAYBACK": (INSTALL, "Foreground service: media playback"),
    P + "FOREGROUND_SERVICE_MEDIA_PROCESSING": (INSTALL, "Foreground service: media processing"),
    P + "FOREGROUND_SERVICE_CONNECTED_DEVICE": (INSTALL, "Foreground service: connected device"),
    P + "FOREGROUND_SERVICE_MICROPHONE": (INSTALL, "Foreground service: microphone"),
    P + "FOREGROUND_SERVICE_CAMERA": (INSTALL, "Foreground service: camera"),
    P + "FOREGROUND_SERVICE_LOCATION": (INSTALL, "Foreground service: location"),
    P + "FOREGROUND_SERVICE_PHONE_CALL": (INSTALL, "Foreground service: phone call"),
    P + "FOREGROUND_SERVICE_SHORT_SERVICE": (INSTALL, "Foreground service: short task"),
    P + "WAKE_LOCK": (INSTALL, "Keep the phone from sleeping"),
    P + "RECEIVE_BOOT_COMPLETED": (INSTALL, "Start when the phone starts"),
    P + "USE_EXACT_ALARM": (INSTALL, "Alarms at an exact time (alarm and calendar apps)"),
    P + "VIBRATE": (INSTALL, "Vibrate"),
    P + "MODIFY_AUDIO_SETTINGS": (INSTALL, "Change audio settings"),
    P + "TRANSMIT_IR": (INSTALL, "Use the infrared (IR) blaster"),
    P + "NFC": (INSTALL, "Use NFC"),
    P + "POST_PROMOTED_NOTIFICATIONS": (INSTALL, "Live Update notifications"),
    P + "BLUETOOTH": (INSTALL, "Bluetooth (older Android)"),
    P + "BLUETOOTH_ADMIN": (INSTALL, "Bluetooth settings (older Android)"),
    P + "SET_ALARM": (INSTALL, "Set alarms in the clock app"),
    P + "EXPAND_STATUS_BAR": (INSTALL, "Expand the status bar"),
    P + "QUERY_ALL_PACKAGES": (INSTALL, "See all installed apps"),
    P + "UPDATE_PACKAGES_WITHOUT_USER_ACTION": (INSTALL, "Update itself without asking each time"),
    P + "ENFORCE_UPDATE_OWNERSHIP": (INSTALL, "Keep ownership of its own updates"),
    "com.android.alarm.permission.SET_ALARM": (INSTALL, "Set alarms in the clock app"),
}


def summarize(package: str, entries, min_sdk: int):
    """Group the permissions of one APK.

    entries: index-v1 "uses-permission" lists, items [name, maxSdkVersion or None].
    min_sdk: the APK's minSdkVersion; a permission that only applies up to an older
    Android version than that never applies, so it is left out.
    Returns {group: [(label, name)]}, the app-internal permissions counted separately.
    """
    groups = {ASK: [], SPECIAL: [], INSTALL: []}
    internal = 0
    seen = set()
    for entry in entries or []:
        if not isinstance(entry, (list, tuple)) or not entry or not isinstance(entry[0], str):
            continue
        name = entry[0]
        max_sdk = entry[1] if len(entry) > 1 else None
        if isinstance(max_sdk, int) and max_sdk < min_sdk:
            continue
        if name in seen:
            continue
        seen.add(name)
        if name.startswith(package + "."):
            internal += 1  # e.g. <package>.DYNAMIC_RECEIVER_NOT_EXPORTED_PERMISSION
            continue
        group, label = LABELS.get(name, (INSTALL, None))
        if label is None:
            label = name.rsplit(".", 1)[-1].replace("_", " ").capitalize() + " (not described yet)"
        groups[group].append((label, name))
    for items in groups.values():
        items.sort()
    return groups, internal


def has_internet(entries) -> bool:
    return any(isinstance(e, (list, tuple)) and e and e[0] == P + "INTERNET" for e in entries or [])
