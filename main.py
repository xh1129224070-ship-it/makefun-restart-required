import os
line = "Restart now? We know you have 40 unsaved tabs and a deadline in 9 minutes — that's exactly why we picked now to move the settings icon two pixels left."
print(line)
out = os.environ.get("MAKEFUN_OUTPUT", "/output")
os.makedirs(out, exist_ok=True)
open(os.path.join(out, "entry.txt"), "w").write(line + "\n")
