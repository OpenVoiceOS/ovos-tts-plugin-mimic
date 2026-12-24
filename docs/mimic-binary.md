# The mimic program
<!-- agent-hint
covers: how the plugin finds the mimic program and how to get it
source: ovos_tts_plugin_mimic/__init__.py, .github/workflows/build-tests.yml, compile_mimic.sh, Dockerfile
generated: no
verify: python3 docs/check_examples.py
see: voices.md
-->

The plugin does not contain the speech engine. This page tells you how the plugin finds
the `mimic` program, and how to get that program.

## How the plugin finds it

The TTS plugin uses the first of these:

1. The `binary` key of the plugin configuration. The plugin expands `~` in this path.
2. A `mimic_tn` file, the program that holds the [Trinity voice](voices.md#the-trinity-voice).
3. The `mimic` program on `PATH`.

It looks for the `mimic_tn` file at these paths, in this order:

| Order | Path |
| :--- | :--- |
| 1 | `$XDG_CONFIG_HOME/<base_folder>/voices/mimic_tn` |
| 2 | `$XDG_CONFIG_HOME/mycroft/voices/mimic_tn` |
| 3 | `<data_dir>/voices/mimic_tn` |
| 4 | `/opt/mycroft/voices/mimic_tn` |

`<base_folder>` is the OVOS base folder name, `mycroft` by default.
`<data_dir>` is the `data_dir` key of `mycroft.conf`.

When the plugin finds no program, it loads without an error, and each synthesis fails.
ovos-audio then uses the `fallback_module` TTS plugin, when you set one.

The [G2P plugin](g2p.md) does not look for `mimic_tn`.

## Install the `.deb` package (amd64)

The tests of this repository install this package on Ubuntu:

```bash
curl -fsSL -o /tmp/mimic.deb "https://forslund.github.io/mycroft-desktop-repo/pool/main/m/mimic/mimic_1.3.0.0_amd64.deb"
echo "7ca71652210ce6a5ed47311fdfb4836f080337840ed1e607b6a79505a4faf2f9  /tmp/mimic.deb" | sha256sum --check --strict
sudo apt-get update
sudo apt-get install /tmp/mimic.deb
```

Do not install the file when the checksum does not match.
The package comes from [forslund's repository](https://forslund.github.io/mycroft-desktop-repo/).

## Build from source

A build needs `git`, `make`, `gcc`, `pkg-config`, `automake`, `libtool` and the ALSA
development files. The script `compile_mimic.sh` also needs the ICU development files
(`libicu-dev` on Debian and Ubuntu). The `dependencies.sh` script of mimic1 also needs `wget`,
`unzip` and `patch` when the PCRE2 development files are not installed.

The script `compile_mimic.sh` in this repository builds Mimic 1.2.0.2 with ALSA audio.
It clones the source into a `mimic/` directory below the current directory.
It installs the program under that directory. The optional argument is the number of CPU cores.

```bash
bash compile_mimic.sh 4
```

Then set `binary` to the path of the `mimic` program under `mimic/`.

The `Dockerfile` shows a system-wide build of the
[mimic1 source](https://github.com/MycroftAI/mimic1) with `dependencies.sh`, `autogen.sh`,
`configure`, `make` and `make install`.

---
[Home](index.md) · [Next →](voices.md)
