"""Static checks shared by local verification and the unsigned device kit build."""
from pathlib import Path
import json
import plistlib
import struct
import sys
import zipfile

root = Path(__file__).resolve().parents[2]
def body(p): return (root / p).read_text()
event = body("shims/appkit/spevent.m")
joy = body("shims/appkit/spjoystick.m")
monitor = body("shims/appkit/spnexionsmonitor.m")
settings = body("apps/client/spsettings.swift")
assert "sp_kb_button_update();" in event and "sp_keyboard_touched(" in event
assert "touch.view == self" in event and "gesture.numberOfTouches != 2" in event
assert "sp_touch_key(0x53, YES);" in joy and "sp_touch_key(0x53, NO);" in joy
assert "if (toggle) [self toggleAutoRun];" in joy and "_autoRunArmed = NO;" in joy
assert "five.numberOfTouchesRequired = 5" in event and "self.hidden = YES;" in monitor
assert "sp_nexions_monitor_on_start" not in event + settings and "batteryLevel" in monitor
assert plistlib.loads((root / "apps/client/Info.plist").read_bytes())["CFBundleVersion"] == "121204"
addon = root / "addon/SPTouchBars"
assert "## Interface: 16001" in (addon / "SPTouchBars.toc").read_text()
tga = (addon / "SPTouchBars.tga").read_bytes()
assert struct.unpack("<HHBB", tga[12:18])[:3] == (1024, 256, 32)
if len(sys.argv) > 1:
    with zipfile.ZipFile(sys.argv[1]) as z:
        assert z.testzip() is None
        assert json.loads(z.read("kit.json"))["version"] == "1.12.3"
        for platform in ("ios", "xros"):
            prefix = f"{platform}/Slashplayed.app/"
            app = plistlib.loads(z.read(prefix + "Info.plist"))
            helper = plistlib.loads(z.read(prefix + "PlugIns/SPJitHelper.appex/Info.plist"))
            assert app["CFBundleIdentifier"] == helper["CFBundleIdentifier"] == "@BUNDLE_ID@"
            assert app["CFBundleVersion"] == "121204"
            assert app["CFBundleShortVersionString"] == "1.12.3"
            for f in ("SPTouchBars.lua", "SPTouchBars.toc", "SPTouchBars.tga"):
                assert z.read(prefix + "addons/SPTouchBars/" + f) == (addon / f).read_bytes()
        assert all(not n.endswith(("embedded.mobileprovision", ".p12", ".p8", ".ipa")) for n in z.namelist())
print("Alpha 4 source checks passed" + ("; device kit checks passed" if len(sys.argv) > 1 else ""))
