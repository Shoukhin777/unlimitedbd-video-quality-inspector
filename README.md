# UnlimitedBD Video Quality Inspector

Created and owned by Shoukhin.

Inspect local MP4/MOV media using bounded FFprobe metadata and FFmpeg freeze/silence detection, reporting review candidates rather than treating creative stillness as a defect.

## Quick start

Python 3.10 or newer; standard library only. Use a dedicated trusted local workspace. No installation into a live service is required.

For real media inspection, pass --media VIDEO.mp4 --ffprobe TRUSTED_FFPROBE --ffmpeg TRUSTED_FFMPEG. Input must be trusted and at most 120 seconds. Review flagged stillness or silence manually; actual output is not an automatic approval.

```sh
python tool.py example.json
```

## Tests

```sh
python -m unittest -v
```

## AI and automation integration

Input: Expected dimensions, duration tolerance and audio requirement; fixture analysis or trusted local video and installed binaries.

Output: Video format and duration compliance, detected freeze and silence event counts, explicit review status.

Limitations: Trusted local files only; no arbitrary FFmpeg flags, file modification or automatic quality approval. Freeze and silence events may be intentional. No visual aesthetic, speech, caption or perceptual quality certification. Limits: 120 seconds maximum media duration, 512 MiB input, 1920x1080 analysis via scaling.

Use only authorized data and systems. Do not publish local inventories, credentials or configuration. This is a scoped v0.1 community implementation, not a certification of the original private deployment.

[project-metadata.json](project-metadata.json) · [llms.txt](llms.txt)

## Search topics

#Ffmpeg #Ffprobe #QualityControl #Video #Audio #Python #OpenSource #UnlimitedbdLabs #Automation

## License

MIT. See LICENSE.
