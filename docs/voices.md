# Voices
<!-- agent-hint
covers: the voice catalog, the supported languages, custom voices and the Trinity voice
source: ovos_tts_plugin_mimic/__init__.py
generated: no
verify: python3 docs/check_examples.py
see: mimic-binary.md, synthesis.md
-->

This page tells you which voices you can select with the `voice` key.

## Voice list

The package registers these voices for OpenVoiceOS configuration tools:

| Language | `voice` | Gender | Display name |
| :--- | :--- | :--- | :--- |
| en-GB | `ap` | male | Alan Pope |
| en-US | `slt` | female | slt |
| en-US | `kal` | male | kal |
| en-US | `awb` | male | awb |
| en-US | `rms` | male | rms |
| en-US | `trinity` | female | Trinity |

The list includes `trinity` only when the plugin finds a [`mimic_tn` file](mimic-binary.md).
When `voice` is unset or `default`, the plugin uses `ap`.

To see the voices that your `mimic` program contains, run `mimic -lv`.

```json
{
  "tts": {
    "module": "ovos-tts-plugin-mimic",
    "ovos-tts-plugin-mimic": {
      "voice": "slt"
    }
  }
}
```

## Languages

The plugin does not select a voice from the language of the request.
It uses the configured `voice` for text in every language.

| Language | Voices |
| :--- | :--- |
| pt-PT | not supported |
| pt-BR | not supported |
| es-CO | not supported |
| fr-FR | not supported |
| it-IT | not supported |
| de-DE | not supported |
| nl-NL | not supported |
| da-DK | not supported |
| kab | not supported |
| hi-IN | not supported |
| bn-IN | not supported |
| mwr | not supported |
| en-GB | `ap` |
| en-US | `slt`, `kal`, `awb`, `rms`, `trinity` |

## Custom voices

The plugin gives the value of `voice` to `mimic -voice` without a change.
mimic also accepts the path or the URL of a `.flitevox` voice file.
Use an absolute path, because the plugin does not expand `~` in `voice`.
Compatible voices are on the
[festvox flite voice page](http://www.festvox.org/flite/packed/flite-2.0/voices/).

```json
{
  "tts": {
    "module": "ovos-tts-plugin-mimic",
    "ovos-tts-plugin-mimic": {
      "voice": "http://www.festvox.org/flite/packed/flite-2.0/voices/cmu_us_fem.flitevox",
      "binary": "~/mimic1/mimic"
    }
  }
}
```

## The Trinity voice

Mycroft gave the female voice Trinity to its subscribers as a `mimic` program with the voice
compiled in. The file name is `mimic_tn`.

When `binary` is unset and the plugin finds `mimic_tn`, the plugin runs that program for
every voice, not only for `trinity`. To use a different `mimic` program, set `binary`.

To select the voice and the program directly:

```json
{
  "tts": {
    "module": "ovos-tts-plugin-mimic",
    "ovos-tts-plugin-mimic": {
      "voice": "trinity",
      "binary": "/opt/mycroft/voices/mimic_tn"
    }
  }
}
```

---
[← Prev](mimic-binary.md) · [Home](index.md) · [Next →](synthesis.md)
