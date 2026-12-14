# DiffMerge

**[SourceGear](https://github.com/sourcegear/diffmerge)** develops DiffMerge. This independent Spanish translation targets the [5.0.0 development source at 22c356e](https://github.com/sourcegear/diffmerge/tree/22c356e3a8ebd8b8a6b24a4246f2fe9e48a52f66).

[Release 5.0.0-dev](https://github.com/kaoskinkae/DiffMerge/releases/tag/v5.0.0-dev) · [Download ZIP](https://github.com/kaoskinkae/DiffMerge/releases/download/v5.0.0-dev/DiffMerge-5.0.0-dev.zip) · [Guía en castellano](GUIA.md) · [Spanish catalog](es.po) · [Original releases](https://github.com/sourcegear/diffmerge/releases)

**[Submitted to SourceGear for review · issue #15](https://github.com/sourcegear/diffmerge/issues/15)** on 14 December 2026. [Download the submitted catalog and integration ZIP](https://github.com/user-attachments/files/36305113/DiffMerge-es-catalogo.zip). Official inclusion is pending.

## Light and dark modes

For a white background, open **DiffMerge → Preferencias… → Aspecto**, select **Claro** and click **OK**. Select **Oscuro** for dark mode or **Usar ajustes del sistema** to follow macOS. This preference only affects DiffMerge.

[Instrucciones en castellano](GUIA.md#fondo-blanco-en-diffmerge-es)

## Choose your workflow

| Goal | Use |
| --- | --- |
| Review Spanish terminology | [es.po](es.po) contains 668 messages covering menus, dialogs, file comparisons, merges and preferences. |
| Try a Spanish macOS build | [macos-es.patch](macos-es.patch) loads the Spanish catalog and builds the app without packaging a disk image. |
| Compare XML and binary property lists | [comparar.py](comparar.py) also works independently of the localization. It defaults to the installed DiffMerge application. |

The translation requires a build that loads the catalog. Copying an es.lproj folder into [SourceGear’s legacy 4.2.1 release](https://www.sourcegear.com/diffmerge/downloads.html) is insufficient. Some built-in controls and hard-coded text may remain in English.

## Build on macOS

Use Git, Python 3.8+ and the Apple command line developer tools. Start in this repository. Use a fresh checkout for the upstream source. The build compiles wxWidgets and needs several GB of space. Keep the top-level make sequential.

```sh
python3 catalog.py
python3 test_plist.py
git clone https://github.com/sourcegear/diffmerge.git upstream
git -C upstream checkout 22c356e3a8ebd8b8a6b24a4246f2fe9e48a52f66
git -C upstream apply ../macos-es.patch
(cd upstream/sgdm3 && ARCH=x86_64 make -f Makefile.Apple)
app="upstream/builds/Apple/x86_64/Release/tmp/5.0.0.0.dev/DiffMerge.app"
mkdir -p "$app/Contents/Resources/es.lproj"
cp diffmerge.mo "$app/Contents/Resources/es.lproj/"
```

The example targets Intel. The patch forces Spanish for evaluation. An upstream integration should respect language preferences. Keep the original application intact. Local builds are unnotarized.

## Validation

The catalog compiler checks format variables, shortcuts, line breaks and gettext round trips. An Intel build compiled locally and a separate wxWidgets loader test returned “Archivo” for the File menu. On 14 December 2026, we confirmed the white main window, Spanish menus and file selection dialog, and opened two sample XML `.plist` files side by side in the Intel macOS development build. Other dialogs still need visual review. Report clipped labels with a screenshot using sample files only.

## Credits

SourceGear created the application and English messages. The Spanish catalog and accompanying code are offered under [GPLv3](LICENSE).

<sub>Spanish localization · kaoskinkae · Assisted by OpenAI Codex</sub>
