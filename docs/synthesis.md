# Synthesis
<!-- agent-hint
covers: the mimic command line, SSML, phonetic spellings, visemes, the cache, Python use and entry points
source: ovos_tts_plugin_mimic/__init__.py, ovos_tts_plugin_mimic/locale/en-US/phonetic_spellings.txt, pyproject.toml
generated: no
verify: python3 docs/check_examples.py
see: voices.md, g2p.md
-->

This page tells you what the plugin does with a sentence, and how to use the plugin from Python.

## The command

For each sentence, the plugin runs `mimic` with these arguments:

```text
mimic -voice <voice> -psdur -ssml [--setf duration_stretch=<value>] -o <wav_file> -t <sentence>
```

The output is a WAV file. `-psdur` makes `mimic` print the phonemes of the sentence.

## SSML

ovos-audio removes all SSML tags from speech that it plays, because the plugin declares no
supported tags. ovos-tts-server also removes them. A direct call of `get_tts` gives your text
to `mimic -ssml` without a change.

## Phonetic spellings

The file [`phonetic_spellings.txt`](../ovos_tts_plugin_mimic/locale/en-US/phonetic_spellings.txt)
lists words with the spelling that `mimic` reads in their place. For example, it replaces `ai`
with `A.I.`. ovos-audio applies the list to speech that it plays, when the language of the
request is en-US. ovos-tts-server and a direct call of `get_tts` do not apply it.

## Phonemes and mouth movements

`get_tts` returns the file path and a list of pairs. Each pair is a phone and the time that
`mimic` prints for it. `viseme` changes each pair into a mouth shape code and a number.

```python
from ovos_tts_plugin_mimic import MimicTTSPlugin

tts = MimicTTSPlugin(config={"voice": "ap", "duration_stretch": 1.2})
wav_file, phonemes = tts.get_tts("good morning", "morning.wav")
for code, time in tts.viseme(phonemes):
    print(code, time)
```

The `voice` argument of `get_tts` overrides the configured voice for one call.
The method accepts a `lang` argument and does not use it.

## Cache

ovos-plugin-manager keeps the audio of each sentence in a cache. The cache key holds the
plugin name, the voice and the language. It does not hold `duration_stretch` or `binary`.
After you change one of these two keys, restart the program that speaks.
When `persist_cache` is `true`, also delete the persistent cache directory.

## Entry points

| Group | Name | Object |
| :--- | :--- | :--- |
| `opm.tts` | `ovos-tts-plugin-mimic` | `MimicTTSPlugin` |
| `opm.tts.config` | `ovos-tts-plugin-mimic.config` | `MimicTTSPluginConfig` |
| `opm.g2p` | `ovos-g2p-plugin-mimic` | `MimicPhonemesPlugin` |

---
[← Prev](voices.md) · [Home](index.md) · [Next →](g2p.md)
