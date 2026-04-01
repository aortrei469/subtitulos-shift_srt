#!/usr/bin/env python3
import re
import sys


def shift_timestamp(ts_str, offset_seconds):
    """Shift a timestamp by offset_seconds (can be negative)."""
    ts_str = ts_str.strip().replace(",", ".")
    h, m, s = ts_str.split(":")
    hours = int(h)
    minutes = int(m)
    seconds = float(s)

    total_seconds = hours * 3600 + minutes * 60 + seconds + offset_seconds

    if total_seconds < 0:
        total_seconds = 0

    hours = int(total_seconds // 3600)
    minutes = int((total_seconds % 3600) // 60)
    seconds = total_seconds % 60

    return f"{hours:02d}:{minutes:02d}:{seconds:06.3f}".replace(".", ",")


def process_srt(input_file, output_file, offset_seconds):
    with open(input_file, "r", encoding="utf-8-sig") as f:
        content = f.read()

    pattern = r"(\d{2}:\d{2}:\d{2}[,\.]\d{3})\s*-->\s*(\d{2}:\d{2}:\d{2}[,\.]\d{3})"

    def replace_timestamps(match):
        start_ts = match.group(1)
        end_ts = match.group(2)
        new_start = shift_timestamp(start_ts, offset_seconds)
        new_end = shift_timestamp(end_ts, offset_seconds)
        return f"{new_start} --> {new_end}"

    new_content = re.sub(pattern, replace_timestamps, content)

    with open(output_file, "w", encoding="utf-8") as f:
        f.write(new_content)

    print(f"Processed: {input_file} -> {output_file}")
    print(f"Offset: {offset_seconds:+f} seconds")


if __name__ == "__main__":
    if len(sys.argv) != 4:
        print(f"Usage: {sys.argv[0]} <input.srt> <output.srt> <seconds>")
        print(
            "Example: {sys.argv[0]} example.srt example_shifted.srt 5  # adds 5 seconds"
        )
        print(
            "Example: {sys.argv[0]} example.srt example_shifted.srt -3  # subtracts 3 seconds"
        )
        sys.exit(1)

    input_file = sys.argv[1]
    output_file = sys.argv[2]
    offset_seconds = float(sys.argv[3])

    process_srt(input_file, output_file, offset_seconds)
