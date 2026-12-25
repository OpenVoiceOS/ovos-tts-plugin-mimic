# ovos-tts-plugin-mimic
<!-- agent-hint
covers: what the plugin does, how to install it, the configuration keys and a Python example
source: ovos_tts_plugin_mimic/__init__.py, pyproject.toml
generated: no
verify: python3 docs/check_examples.py
see: docs/index.md
-->

This [OpenVoiceOS](https://github.com/OpenVoiceOS) plugin gives your assistant a voice with
[Mimic 1](https://github.com/MycroftAI/mimic1), an offline text-to-speech engine.
The plugin runs the `mimic` program on your device. The voices that the package registers are English.
The package also has a G2P plugin that makes mouth movements from text.

## Install

The plugin needs the Python package and the `mimic` program.

```bash
uv pip install --prerelease=allow ovos-tts-plugin-mimic
```

The flag is necessary because release 0.3.0 requires `ovos-plugin-manager` below 1.0.0.
The releases that accept `ovos-plugin-manager` 2.1.0 or later are prereleases.

Run the command in the environment that runs OpenVoiceOS.
Then get the [`mimic` program](docs/mimic-binary.md) and restart OpenVoiceOS.

## Configuration

Select the plugin in `mycroft.conf`:

```json
{
  "tts": {
    "module": "ovos-tts-plugin-mimic",
    "ovos-tts-plugin-mimic": {}
  }
}
```

Put these keys in the `ovos-tts-plugin-mimic` block. Each key is optional.

| Key | Default | Effect |
| :--- | :--- | :--- |
| `voice` | `ap` | The voice that the plugin gives to `mimic -voice`. See [Voices](docs/voices.md). |
| `binary` | unset | The path of the `mimic` program. When unset, the plugin [searches for it](docs/mimic-binary.md). |
| `duration_stretch` | unset | The value of the mimic `duration_stretch` setting. When unset, the plugin does not set it. |

## Example

This Python code writes one sentence to a WAV file. It needs the `mimic` program.

```python
from ovos_tts_plugin_mimic import MimicTTSPlugin

tts = MimicTTSPlugin(config={"voice": "slt"})
wav_file, phonemes = tts.get_tts("hello world", "hello.wav")
visemes = tts.viseme(phonemes)
```

## Documentation

| Page | What you get there |
| :--- | :--- |
| [The mimic program](docs/mimic-binary.md) | How the plugin finds `mimic`, and how to get it |
| [Voices](docs/voices.md) | The voice list, the languages, custom voices and the Trinity voice |
| [Synthesis](docs/synthesis.md) | What the plugin does with your text, and how to use it from Python |
| [Mouth movements (G2P)](docs/g2p.md) | The `ovos-g2p-plugin-mimic` plugin |
| [TTS server container](docs/tts-server.md) | The container image that serves Mimic over HTTP |
| [OVOS technical manual](https://openvoiceos.github.io/beta-technical-manual/tts-plugins-reference/) | This plugin with the other TTS plugins |

## Credits

- [Mimic 1](https://github.com/MycroftAI/mimic1) by Mycroft AI is the speech engine.
- `compile_mimic.sh` is copyright 2017 Mycroft AI Inc., under Apache-2.0.

## License

[Apache-2.0](LICENSE)
