# TTS server container
<!-- agent-hint
covers: the container image that serves the plugin with ovos-tts-server
source: Dockerfile, docker-compose.yml, .github/workflows/docker.yml
generated: no
verify: python3 docs/check_examples.py
see: voices.md
-->

The `Dockerfile` builds an image that serves this plugin over HTTP with
[`ovos-tts-server`](https://github.com/OpenVoiceOS/ovos-tts-server).
The build compiles Mimic 1 with its voices, so synthesis needs no network.

## Run it

The `docker.yml` workflow publishes the image with the `dev` tag on each push to `dev`.

```bash
docker run -p 9666:9666 ghcr.io/openvoiceos/ovos-tts-plugin-mimic:dev
curl "http://localhost:9666/synthesize/hello%20world" --output hello.wav
```

## Build it

The `MIMIC_VOICE` build argument sets the configured voice of the image. The default is `ap`.

```bash
docker build --build-arg MIMIC_VOICE=slt -t mimic-tts .
docker run -p 9666:9666 mimic-tts
```

The file `docker-compose.yml` names the `latest` tag of the image. A build of `dev` does not
get this tag. To run the image that is built from `dev`, change the `image` line to
`ghcr.io/openvoiceos/ovos-tts-plugin-mimic:dev`.

## Requests

| Route | Use |
| :--- | :--- |
| `/status` | The plugin name, the languages and the configured voice |
| `/synthesize/{utterance}` | Audio of the text in the path |
| `/v2/synthesize?utterance=...` | Audio of the text in the `utterance` parameter |

The two audio routes accept a `voice` parameter, for example `?voice=rms`.
The server also has routes that are compatible with other TTS APIs, ElevenLabs included.
See the [ovos-tts-server repository](https://github.com/OpenVoiceOS/ovos-tts-server).

The image starts the server with `--cache`, so the server keeps the audio files.

---
[← Prev](g2p.md) · [Home](index.md)
