# Nexions Enhanced Alpha 4 test candidate

Base: upstream Slashplayed 1.12.3, retaining its launcher, signing, pairing, VPN and keyboard. Enhanced touch overlay and add-on ported from the Nexions 1.7.0 Alpha 3 source that built run 45469687241. Original Slashplayed and the Enhanced touch fork remain credited under their original licenses.

- Drag the joystick up to the circular arrow and release, or tap the arrow, to send WoW's default keypad Clear / Num Lock autorun binding. The arrow shows the swipe target, not the game's internal autorun state. Move the joystick to move the arrow; its size and visibility can be changed in the joystick settings.
- Pinch on the game canvas with two fingers for wheel-based camera zoom. It does not change rendering scale or consume joystick or HUD touches.
- Hold five fingers to toggle the compact FPS / iOS thermal state / battery HUD. It starts hidden.
- No changes to rendering, power settings, FPS caps, signing behavior or entitlement templates. No persistent background audio, fake keepalive, or PiP included in this kit. iOS foreground/background transitions and live PiP remain a separate device experiment; working video PiP is not evidence that the game stays connected.

## Install and test (Windows, candidate only)

Use the Windows Companion from the official 1.12.3 release with this kit, not its default official kit. From its folder with the custom zip, run `.\slashplayed-cli.exe --kit .\slashplayed-device-kit.zip`. Use the same Apple ID/team and same installed app identifier and do not delete the existing app. Restore Alpha 3 using its original kit and Companion if needed. Installability, retained files, the Battle.net login, stored add-ons, signing renewal, LTE, pinch direction, joystick drag cancel and keyboard/pointer behavior have to be checked on the actual iPhone.
