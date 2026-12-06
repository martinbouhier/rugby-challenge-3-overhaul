# RC3 Realistic Movement

**v1.0.0 — First public release**

A gameplay mod for Rugby Challenge 3 on Windows, focused on realistic off-ball positioning and modern attacking structures.

## Features

- Compact three-player forward pods, with a target internal spacing of 0.5 m.
- Two-playmaker attacking structure and progressive backline depth.
- Dynamic pod reference points for improved positioning near touchlines.
- Adjusted pod offsets to reduce clustering behind the ruck.
- Reduced repositioning urgency.
- No changes to the game executable or controller mappings.

## Installation

1. Download and extract `RC3-Realistic-Movement-v1.0.0.zip`.
2. Install Python 3 if needed, close the game, and open PowerShell as administrator in the extracted folder.
3. Run:

```powershell
python install.py
```

For a different installation directory:

```powershell
python install.py --game "D:\Games\Rugby Challenge 3"
```

Allow roughly 4 GB of free disk space. The installer checks formation hashes, patches two XML entries inside `pkcmn.pak`, verifies the resulting archive and saves a backup before replacing it. Unsupported formation versions are rejected. Compatible source hashes include the original formations used during development, v0.13, v0.14b and v0.14c. Other mods affecting these entries may be incompatible.

## Uninstallation

With the game closed, run:

```powershell
python install.py --restore
```

Use the same `--game` argument if needed. This restores the entire pre-installation PAK from `pkcmn.pre_realistic_movement_v1.bak`, including any other content it contained. Changes made to the PAK after installation will be lost on restore. Keep a separate backup if needed.

## Known limitations

- Passing logic, forward-pass detection and ruck participation limits are unchanged.
- Positioning depends on the original game engine; exact spacing and touchline adaptation are not guaranteed in every phase.
- The final formations were tested in-game by the mod author. The public installer was tested on synthetic PAK archives, not on a separate clean game installation.

## Technical details

The release contains a Python installer and delta patches for `ruged/formations/ruck_attack.xml` and `ruged/formations/twopod_attack.xml`. No complete original game archive, executable or full XML replacement is distributed. Python standard library only.

## Disclaimer

Unofficial community modification. Not affiliated with the original game developers. A legitimate copy of Rugby Challenge 3 is required. Game assets and trademarks belong to their respective owners.
