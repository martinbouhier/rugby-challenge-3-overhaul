# RC3 Realistic Rucks v1.0

A gameplay patch for Rugby Challenge 3 (Windows) that reduces excessive ruck commitments in 15-a-side rugby. The patch reduces an identified internal limit from six to three and adds guards to two recruitment paths. Repeatedly pressing X can no longer flood the ruck in the tested build, according to an in-game test by the project author.

## Requirements and compatibility
- Your own installed copy of Rugby Challenge 3 and Python 3.
- Only the exact executable fingerprint listed below is supported. Steam and other builds have not been independently tested.
- Close the game before installing or restoring. Administrator permissions may be required in Program Files.
- No game executable, database or assets are distributed. The patch does not change team tactics, XML formations or databases. It is designed to preserve sevens behavior, but sevens has not been independently play-tested. It does not change the ruck timer.

## Install
Extract the release ZIP, open PowerShell in the extracted folder, and run:

```powershell
python .\RC3_Ruck_Limit_V2.py --verify
python .\RC3_Ruck_Limit_V2.py
```

If verification reports `Original compatible`, proceed with installation. Enter `SI` (Spanish for yes) when prompted. `V2 ya esta instalado` means the patch is already installed. For a different installation path, append `--path "D:\Games\Rugby Challenge 3\RugbyChallenge3.exe"` to each command. The default path is `C:\Program Files (x86)\Wicked Witch Software\Rugby Challenge 3\RugbyChallenge3.exe`.

## Uninstall
Close the game and run:

```powershell
python .\RC3_Ruck_Limit_V2.py --restore
```

Enter `SI`. Keep the automatically created `RugbyChallenge3.exe.rucklimit-v2.original.bak` next to the executable. Use the same `--path` as for installation if needed. Unknown hashes are rejected; do not bypass this check. Game updates or other executable patches may be incompatible. Use offline play; online compatibility and anti-cheat behavior have not been tested.

## Technical verification
The installer checks SHA-256 and original byte signatures before writing, validates the resulting hash, and verifies restoration. The public installer is unchanged from the tested V2 script.

- Original executable SHA-256: `d9f112b068625e690c20f4f10e82bf5b37e586f5b16bbddcc26baa4951cfc9e0`
- Patched executable SHA-256: `fe537f7bc932bfc91d7941692eb423b1a9ff5e807abce6b9312a288e006b348a`
- Installer SHA-256: `2150fdbd066f7ef2c4a9f78efd00422c7da26f93fb58893aca00416c6bdbe814`

## Credits and status
Community-made, unofficial patch. Developed with AI-assisted reverse engineering and coding; tested in-game by the project author. Not affiliated with the game's developers or publishers. Other builds and game situations remain unverified. No permission to redistribute proprietary game files is implied.
