#!/usr/bin/env python3
"""rename_bulk - Bulk rename files with patterns."""
import sys, os, re, pathlib

def rename(directory, pattern, replacement, dry_run=True, regex=False):
    d = pathlib.Path(directory)
    count = 0
    for f in sorted(d.iterdir()):
        if not f.is_file(): continue
        old = f.name
        if regex: new = re.sub(pattern, replacement, old)
        else: new = old.replace(pattern, replacement)
        if old != new:
            count += 1
            if dry_run:
                print(f"  {old} -> {new}")
            else:
                f.rename(d / new)
                print(f"  ✅ {old} -> {new}")
    return count

def sequential(directory, prefix, ext=None, start=1, dry_run=True):
    d = pathlib.Path(directory)
    files = sorted(f for f in d.iterdir() if f.is_file())
    if ext: files = [f for f in files if f.suffix == ext]
    for i, f in enumerate(files, start):
        new = f"{prefix}{i:04d}{f.suffix}"
        if dry_run: print(f"  {f.name} -> {new}")
        else: f.rename(d / new); print(f"  ✅ {f.name} -> {new}")

def main():
    args = sys.argv[1:]
    if not args or '-h' in args:
        print("Usage:\n  rename_bulk.py replace DIR PATTERN REPLACEMENT [--go] [--regex]\n  rename_bulk.py seq DIR PREFIX [--ext .jpg] [--go]"); return
    dry = '--go' not in args
    if dry: print("DRY RUN (add --go to execute)\n")
    if args[0] == 'replace':
        rename(args[1], args[2], args[3], dry, '--regex' in args)
    elif args[0] == 'seq':
        ext = args[args.index('--ext')+1] if '--ext' in args else None
        sequential(args[1], args[2], ext, dry_run=dry)

if __name__ == '__main__': main()
