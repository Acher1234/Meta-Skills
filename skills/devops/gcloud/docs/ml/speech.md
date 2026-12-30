# `gcloud ml speech`

Use Google Cloud Speech to get transcripts of audio. Back to [index](index.md).

### `recognize`  ⚠️ write

Get transcripts of short (less than 60 seconds) audio from an audio file.

```bash
gcloud ml speech recognize AUDIO (--language \| --language-code)
gcloud ml speech recognize 'my-recording.wav' --language-code=en-US
gcloud ml speech recognize 'gs://bucket/myaudio' --language-code=es-ES --sample-rate=2200 --hints=Bueno --encoding=OGG_OPUS --filter-profanity
```

- `--language-code`: The language of the supplied audio as a BCP-47…
- `--sample-rate`: The sample rate in Hertz. For best results, set the sampling rate of the audio…
- `--hints`: A list of strings containing word and phrase "hints" so that the speech…
- `--encoding`: The type of encoding of the file. Required if the file format is not WAV or…
- `--filter-profanity`: If True, the server will attempt to filter out profanities, replacing all but…

Flags: `--audio-channel-count`, `--enable-automatic-punctuation`, `--include-word-time-offsets`, `--max-alternatives`, `--model`, `--separate-channel-recognition`

### `recognize-long-running`  ⚠️ write

Get transcripts of longer audio from an audio file.

```bash
gcloud ml speech recognize-long-running AUDIO (--language \| --language-code)
gcloud ml speech recognize-long-running AUDIO_FILE --language-code=LANGUAGE_CODE --sample-rate=SAMPLE_RATE
gcloud ml speech recognize-long-running AUDIO_FILE --language-code=LANGUAGE_CODE --sample-rate=SAMPLE_RATE --async
```

- `--language-code`: The language of the supplied audio as a BCP-47…
- `--sample-rate`: The sample rate in Hertz. For best results, set the sampling rate of the audio…
- `--async`: Return immediately, without waiting for the operation in progress to complete.

Flags: `--audio-channel-count`, `--enable-automatic-punctuation`, `--encoding`, `--filter-profanity`, `--hints`, `--include-word-time-offsets`, `--max-alternatives`, `--model`, `--output-uri`, `--separate-channel-recognition`
