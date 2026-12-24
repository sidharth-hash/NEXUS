# NEXUS Companion v2.0 source

Includes the WebView wrapper, UsageStatsManager bridge, schedule synchronisation, and an AccessibilityService focus blocker.

## Build
A cloud-build workflow is included at `.github/workflows/build-apk.yml`. For tablet-only instructions, see `BUILD-ON-TABLET.md`. The project uses Java 17, Gradle 8.9, Android Gradle Plugin 8.7.3, compile SDK 35, and min SDK 26. You can also open the project in Android Studio and build the debug APK.

## Setup
1. Install the APK.
2. In NEXUS Digital Wellbeing, add app labels and enter each target app Android package name.
3. Create recurring schedules using those labels.
4. Tap Enable app blocking and enable NEXUS App Blocking in Android Accessibility settings.
5. Return to NEXUS; changes sync to the native service when saved.

## Limitations
This is a best-effort focus aid, not a tamper-proof security boundary. Users can disable the accessibility service or force-stop the app. It observes only foreground package names, not screen text or window content. Usage Access is a separate permission. OEM power management may affect service behavior. Source is uncompiled and has not been tested on a physical device.


## v1.8 additions
- Native installed-app picker lists launcher apps through a narrow package-visibility query; no QUERY_ALL_PACKAGES permission is requested.
- Focus block screen displays the active schedule and approximate remaining minutes.
- A clearly labelled five-minute emergency exception is available per blocked app. It expires automatically.
- The user can always disable the Accessibility service in Android Settings. Blocking remains best-effort.

The source has not been compiled or tested on a physical device in this environment. Android background-activity launch restrictions and OEM behaviour must be validated before relying on blocking.


## v1.3 native diagnostics

The companion exposes a read-only health snapshot for Accessibility service enablement, Usage Access, notification permission, and battery-optimisation exemption. The web dashboard can open Android battery and app-notification settings and send a test notification. NEXUS does not request battery-optimisation exemption automatically. On Android 13+, grant notification permission in the app's notification settings before testing notifications.

These diagnostics report Android settings state; they do not prove that the Accessibility service is reliably enforcing restrictions. OEM background limits and Android activity-launch rules still require physical-device testing.


## v2.0 reliability updates
- Focus timer events from the web UI now update a native ongoing countdown notification when the APK bridge is present. Pausing, resetting, or completing a session clears that notification.
- Notification permission can be requested at runtime on Android 13 and newer when the user tests notifications.
- Screen-time reports now estimate foreground duration from UsageEvents transitions rather than summing daily UsageStats buckets. Android event availability and OEM behavior can still affect accuracy; values are estimates, not billing-grade measurements.
- Browser-only use remains supported; native features are optional and only work inside the companion APK.
