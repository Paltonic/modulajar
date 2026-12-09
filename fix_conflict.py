import sys

for f in sys.argv[1:]:
    out, state = [], None
    with open(f, encoding="utf-8") as fh:
        for line in fh:
            s = line.rstrip("\r\n")
            if s.startswith("<<<<<<< "):
                state = "ours"; continue
            if s == "=======" and state == "ours":
                state = "theirs"; continue
            if s.startswith(">>>>>>> ") and state == "theirs":
                state = None; continue
            if state != "ours":
                out.append(line)
    with open(f, "w", encoding="utf-8", newline="") as fh:
        fh.writelines(out)
    print("bersih:", f)