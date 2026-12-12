"""cap add android sonrası çalışır: AdMob Uygulama Kimliği, dikey ekran ve versionCode ekler."""
import re, sys, pathlib

APP_ID = "ca-app-pub-1758194132882610~9746608320"
version_code = sys.argv[1] if len(sys.argv) > 1 else "1"

man = pathlib.Path("android/app/src/main/AndroidManifest.xml")
s = man.read_text(encoding="utf-8")

if "com.google.android.gms.ads.APPLICATION_ID" not in s:
    meta = f'        <meta-data android:name="com.google.android.gms.ads.APPLICATION_ID" android:value="{APP_ID}"/>\n'
    assert "</application>" in s, "AndroidManifest: </application> bulunamadi"
    s = s.replace("</application>", meta + "    </application>", 1)

if "android:screenOrientation" not in s:
    assert "<activity" in s, "AndroidManifest: <activity> bulunamadi"
    s = s.replace("<activity", '<activity\n            android:screenOrientation="portrait"', 1)

man.write_text(s, encoding="utf-8")

gr = pathlib.Path("android/app/build.gradle")
g = gr.read_text(encoding="utf-8")
g2, n = re.subn(r"versionCode\s+\d+", f"versionCode {version_code}", g, count=1)
assert n == 1, "build.gradle: versionCode bulunamadi"
gr.write_text(g2, encoding="utf-8")
print("Android yamasi tamam. versionCode =", version_code)
