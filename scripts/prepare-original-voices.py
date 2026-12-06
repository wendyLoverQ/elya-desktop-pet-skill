import argparse
import hashlib
import json
import subprocess
import wave
from pathlib import Path

import av

# Download original recordings and create reference WAVs with provenance and transcripts. TRAE / GPT-6 / model ID unavailable.
parser = argparse.ArgumentParser()
parser.add_argument("manifest", type=Path)
parser.add_argument("output", type=Path)
args = parser.parse_args()
manifest = json.loads(args.manifest.read_text(encoding="utf-8"))
if not isinstance(manifest, dict):
    raise ValueError("Manifest must be a JSON object")
for field in ("character", "language", "voiceActor", "catalogUrl"):
    if not isinstance(manifest.get(field), str) or not manifest[field].strip():
        raise ValueError(f"Manifest {field} is missing")
items = manifest.get("items")
if not isinstance(items, list) or not items:
    raise ValueError("manifest.items must contain original audio URLs and transcripts")
destinations = set()
for item in items:
    if not isinstance(item, dict):
        raise ValueError("Each audio item must be a JSON object")
    for field in ("filename", "title", "url", "text"):
        if not isinstance(item.get(field), str) or not item[field].strip():
            raise ValueError(f"Audio item {field} is missing")
    filename = item["filename"]
    if (Path(filename).name != filename or filename in (".", "..") or
            any(value in filename for value in ("/", "\\", "\0")) or
            Path(filename).suffix.lower() not in (".ogg", ".wav", ".mp3", ".m4a", ".flac", ".aac") or
            not item["url"].startswith("https://")):
        raise ValueError("Each item needs a plain audio filename and HTTPS audio URL")
    source = args.output / filename
    paths = (source, source.with_name(source.stem + ".pcm.wav"), source.with_suffix(".txt"),
             source.with_name(source.name + ".part"))
    for path in paths:
        if path in destinations:
            raise ValueError(f"Audio output names conflict: {path.name}")
        if path.exists():
            raise FileExistsError(f"Refusing to overwrite {path}")
        destinations.add(path)
report_path = args.output / "原版语音清单.json"
if report_path.exists():
    raise FileExistsError(f"Refusing to overwrite {report_path}")
results = []
args.output.mkdir(parents=True, exist_ok=True)

# Persist successful items and failure details without claiming partial output is complete. TRAE / GPT-6 / model ID unavailable.
def save_manifest():
    report_path.write_text(json.dumps({
        "character": manifest["character"],
        "language": manifest["language"],
        "voiceActor": manifest["voiceActor"],
        "catalogUrl": manifest["catalogUrl"],
        "items": results
    }, ensure_ascii=False, indent=2), encoding="utf-8")


for item in items:
    filename = item["filename"]
    url = item["url"]
    text = item["text"]
    source = args.output / filename
    wav_path = source.with_name(source.stem + ".pcm.wav")
    text_path = source.with_suffix(".txt")
    partial = source.with_name(source.name + ".part")
    try:
        try:
            subprocess.run([
                "curl", "--fail", "--location", "--silent", "--show-error",
                "--max-time", "30", url, "--output", str(partial)
            ], check=True)
            partial.rename(source)
        finally:
            if partial.exists():
                partial.unlink()
        if source.stat().st_size == 0:
            raise ValueError(f"Empty original audio: {filename}")
        with av.open(str(source)) as container:
            if not container.streams.audio:
                raise ValueError(f"Downloaded file contains no audio stream: {filename}")
            stream = container.streams.audio[0]
            codec = stream.codec_context.name
            original_rate = stream.codec_context.sample_rate
            resampler = av.AudioResampler(format="s16", layout="mono", rate=24000)
            with wave.open(str(wav_path), "wb") as output:
                output.setnchannels(1)
                output.setsampwidth(2)
                output.setframerate(24000)
                for frame in container.decode(audio=0):
                    for converted in resampler.resample(frame):
                        output.writeframes(bytes(converted.planes[0])[:converted.samples * 2])
                for converted in resampler.resample(None):
                    output.writeframes(bytes(converted.planes[0])[:converted.samples * 2])
        with wave.open(str(wav_path), "rb") as audio:
            frame_count = audio.getnframes()
            duration = frame_count / audio.getframerate()
            assert audio.getnchannels() == 1 and audio.getsampwidth() == 2 and audio.getframerate() == 24000
        if frame_count == 0:
            raise ValueError(f"Decoded audio is empty: {filename}")
        text_path.write_text(text + "\n", encoding="utf-8")
    except Exception as error:
        results.append({
            **item,
            "status": "failed",
            "error": {"type": type(error).__name__, "message": str(error)}
        })
        save_manifest()
        raise
    results.append({
        **item,
        "status": "downloaded",
        "originalFile": filename,
        "wavFile": wav_path.name,
        "textFile": text_path.name,
        "originalCodec": codec,
        "originalSampleRate": original_rate,
        "durationSeconds": round(duration, 3),
        "referenceDurationSuitable": 3 <= duration <= 8,
        "sha256": hashlib.sha256(source.read_bytes()).hexdigest()
    })
    save_manifest()
    print(f"{item['title']}: {duration:.3f}s, {codec}, original {original_rate}Hz, WAV 24000Hz mono", flush=True)

print(f"Downloaded and decoded {len(results)} original voice lines.")
