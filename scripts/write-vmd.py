"""Write VMD files from an explicit motion plan and verified model bone names."""

import argparse
import hashlib
import json
import math
from pathlib import Path
import struct


def fixed_text(value, length):
    encoded = value.encode("cp932")
    if len(encoded) > length:
        raise ValueError(f"VMD name exceeds {length} bytes: {value}")
    return encoded.ljust(length, b"\0")


def numbers(value, length):
    if not isinstance(value, list) or len(value) != length:
        raise ValueError(f"Expected {length} numeric components")
    if not all(isinstance(v, (int, float)) and not isinstance(v, bool) and math.isfinite(v) for v in value):
        raise ValueError("Motion components must be finite numbers")
    return value


def write_motion(motion, bones):
    frames = motion.get("boneFrames")
    if not isinstance(frames, list) or not frames:
        raise ValueError("Motion contains no bone frames")
    records, seen, tracks = [], set(), {}
    for item in sorted(frames, key=lambda f: (f["frame"], f["bone"])):
        bone, frame = item["bone"], item["frame"]
        if bone not in bones:
            raise ValueError(f"Bone is absent from the verified rig: {bone}")
        if not isinstance(frame, int) or isinstance(frame, bool) or not 0 <= frame <= 0xFFFFFFFF:
            raise ValueError("Frame must be a nonnegative uint32")
        if (bone, frame) in seen:
            raise ValueError(f"Duplicate bone frame: {bone}, {frame}")
        seen.add((bone, frame))
        translation = numbers(item["translation"], 3)
        rotation = numbers(item["rotation"], 4)
        if abs(sum(v * v for v in rotation) - 1) > 0.0001:
            raise ValueError(f"Rotation must be a normalized XYZW quaternion: {bone}")
        interpolation = item.get("interpolation", [20] * 8 + [107] * 8)
        if not isinstance(interpolation, list) or len(interpolation) != 16 or not all(
            isinstance(v, int) and not isinstance(v, bool) and 0 <= v <= 127 for v in interpolation
        ):
            raise ValueError("Interpolation requires 16 integer values in [0, 127]")
        records.append(
            fixed_text(bone, 15)
            + struct.pack("<I3f4f", frame, *translation, *rotation)
            + bytes(interpolation * 4)
        )
        tracks.setdefault(bone, []).append((frame, translation, rotation))
    last_frame = max(frame for _, frame in seen)
    if last_frame == 0:
        raise ValueError("Motion must have a nonzero duration")
    if motion.get("loop") is True:
        for bone, track in tracks.items():
            first, last = track[0], track[-1]
            same_translation = all(abs(a - b) < 0.0001 for a, b in zip(first[1], last[1]))
            same_rotation = abs(abs(sum(a * b for a, b in zip(first[2], last[2]))) - 1) < 0.0001
            if first[0] != 0 or last[0] != last_frame or not same_translation or not same_rotation:
                raise ValueError(f"Loop track must cover the motion and join smoothly: {bone}")
    data = (
        b"Vocaloid Motion Data 0002".ljust(30, b"\0")
        + fixed_text(motion["modelName"], 20)
        + struct.pack("<I", len(records))
        + b"".join(records)
        + struct.pack("<5I", 0, 0, 0, 0, 0)
    )
    return data, last_frame / 30, len(tracks)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("motion_plan", type=Path)
    parser.add_argument("output_directory", type=Path)
    args = parser.parse_args()
    plan = json.loads(args.motion_plan.read_text(encoding="utf-8"))
    bone_names = plan.get("bones")
    motions = plan.get("motions")
    if not isinstance(bone_names, list) or not bone_names or not all(
        isinstance(name, str) and name.strip() for name in bone_names
    ):
        raise ValueError("Plan requires verified, nonempty bone names")
    if not isinstance(motions, list) or not motions:
        raise ValueError("Plan contains no motions")
    results = []
    names = set()
    for motion in motions:
        name = motion.get("name")
        if not isinstance(name, str) or not name.strip() or name in (".", "..") or any(
            value in name for value in ("/", "\\", "\0")
        ):
            raise ValueError("Motion name must be a plain file name")
        if name in names:
            raise ValueError(f"Duplicate motion name: {name}")
        names.add(name)
        data, duration, track_count = write_motion(motion, set(bone_names))
        results.append((name, data, duration, track_count))
    args.output_directory.mkdir(parents=True, exist_ok=True)
    paths = [args.output_directory / f"{name}.vmd" for name, *_ in results]
    if any(path.exists() for path in paths):
        raise FileExistsError("Refusing to overwrite existing motion assets")
    report = []
    for path, (_, data, duration, track_count) in zip(paths, results):
        with path.open("xb") as output:
            output.write(data)
        report.append({
            "path": str(path.resolve()),
            "durationSeconds": duration,
            "boneTracks": track_count,
            "sha256": hashlib.sha256(data).hexdigest(),
            "visualValidationRequired": True,
        })
    print(json.dumps({"motions": report}, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
