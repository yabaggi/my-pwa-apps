#!/usr/bin/env python3
"""Regenerate data.js from the two source JSON files.

Usage:
    python3 build_data_js.py
    python3 build_data_js.py --titles job-titles-arabic.json \
                             --analysis job-titles-ai-analysis.json \
                             --out data.js

Defaults: looks for the two JSON files next to this script, then in the
current directory, then in ~/storage/downloads (Termux) and its
musetasks-output subfolder. Writes data.js next to this script.
"""
import argparse
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))


def find(filename):
    candidates = [
        os.path.join(HERE, filename),
        os.path.join(os.getcwd(), filename),
        os.path.expanduser(os.path.join("~/storage/downloads", filename)),
        os.path.expanduser(os.path.join("~/storage/downloads/musetasks-output", filename)),
        os.path.expanduser(os.path.join("~/workspace", filename)),
    ]
    for path in candidates:
        if os.path.exists(path):
            return path
    return None


def main():
    ap = argparse.ArgumentParser(description="Build data.js from the job-titles JSON files.")
    ap.add_argument("--titles", help="path to job-titles-arabic.json")
    ap.add_argument("--analysis", help="path to job-titles-ai-analysis.json")
    ap.add_argument("--prompts", help="path to job-titles-ai-prompts-tools.json (optional)")
    ap.add_argument("--out", default=os.path.join(HERE, "data.js"), help="output data.js path")
    args = ap.parse_args()

    titles_path = args.titles or find("job-titles-arabic.json")
    analysis_path = args.analysis or find("job-titles-ai-analysis.json")
    missing = [n for n, p in [("job-titles-arabic.json", titles_path),
                              ("job-titles-ai-analysis.json", analysis_path)] if not p]
    if missing:
        sys.exit("Could not find: " + ", ".join(missing) +
                 "\nPass --titles / --analysis with explicit paths.")

    with open(titles_path, encoding="utf-8") as f:
        titles = json.load(f)
    with open(analysis_path, encoding="utf-8") as f:
        analysis = json.load(f)

    prompts_path = args.prompts or find("job-titles-ai-prompts-tools.json")
    prompts = {"metadata": {}, "entries": []}
    if prompts_path:
        with open(prompts_path, encoding="utf-8") as f:
            prompts = json.load(f)

    data = {
        "dataset_metadata": titles.get("metadata", {}),
        "categories": titles.get("categories", []),
        "analysis_metadata": analysis.get("metadata", {}),
        "analyses": analysis.get("analyses", []),
        "prompts_metadata": prompts.get("metadata", {}),
        "prompts_tools": prompts.get("entries", []),
    }

    with open(args.out, "w", encoding="utf-8") as f:
        f.write("window.JOB_AI_DATA=")
        json.dump(data, f, ensure_ascii=False, separators=(",", ":"))
        f.write(";\n")

    n_titles = sum(len(s.get("titles", []))
                   for c in data["categories"] for s in c.get("subgroups", []))
    print(f"Titles file : {titles_path}")
    print(f"Analysis    : {analysis_path}")
    print(f"Wrote       : {args.out} ({os.path.getsize(args.out):,} bytes)")
    print(f"Categories  : {len(data['categories'])}")
    print(f"Titles      : {n_titles}")
    print(f"Analyses    : {len(data['analyses'])}")
    print(f"Prompts file: {prompts_path or 'not found (skipped)'}")
    print(f"Prompt/tool entries: {len(data['prompts_tools'])}")


if __name__ == "__main__":
    main()
