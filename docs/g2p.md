# Mouth movements (G2P)
<!-- agent-hint
covers: the ovos-g2p-plugin-mimic plugin, its configuration and its methods
source: ovos_tts_plugin_mimic/__init__.py, pyproject.toml
generated: no
verify: python3 docs/check_examples.py
see: synthesis.md
-->

The package has a grapheme-to-phoneme (G2P) plugin, `ovos-g2p-plugin-mimic`.
It uses `mimic` to get English phonemes and their times from text.

A device that animates a mouth can use it with any TTS plugin. ovos-audio calls it when the
TTS plugin returns no mouth movements.

## Configuration

```json
{
  "g2p": {
    "module": "ovos-g2p-plugin-mimic",
    "ovos-g2p-plugin-mimic": {}
  }
}
```

The plugin has one key. Put it in the `ovos-g2p-plugin-mimic` block.

| Key | Default | Effect |
| :--- | :--- | :--- |
| `binary` | unset | The path of the `mimic` program. When unset, the plugin uses `mimic` on `PATH`. |

## Methods

| Method | Result |
| :--- | :--- |
| `get_arpa(word, lang)` | The ARPA phones in upper case, with `.` for a pause inside the text |
| `utterance2visemes(utterance, lang)` | A list of mouth shape codes with the time of each phone |

`get_arpa` gives a result only when `lang` starts with `en`. For another language it returns
`None`, or raises `OutOfVocabulary` when `ignore_oov` is `False`.

`utterance2visemes` does not use `lang`. The English engine reads the text in all cases.

```python
from ovos_tts_plugin_mimic import MimicPhonemesPlugin

g2p = MimicPhonemesPlugin()
phones = g2p.get_arpa("hello", "en")
visemes = g2p.utterance2visemes("hello world", "en")
```

The [G2P page of the OVOS technical manual](https://openvoiceos.github.io/beta-technical-manual/g2p-plugins/)
tells you how ovos-audio uses a G2P plugin.

---
[← Prev](synthesis.md) · [Home](index.md) · [Next →](tts-server.md)
