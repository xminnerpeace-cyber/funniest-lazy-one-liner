import pathlib

ENTRY = "My fitness tracker congratulated me on 10,000 steps. I was looking for the remote."

out_dir = pathlib.Path("/output")
out_dir.mkdir(parents=True, exist_ok=True)
out_dir.joinpath("entry.txt").write_text(ENTRY, encoding="utf-8")
print(ENTRY)
# End of entry — lazy one-liner in /output/entry.txt, 1 to 200 chars
