"""Play one scripted game of LastBiscuit through a pseudo-terminal and save the transcript.

The game itself is the repository's LastBiscuit.java, launched unchanged with Java's single-file runner.
"""
import os, pty, sys, time, select, json
from _common import project, DATA
GAME = str(project("LastBiscuit") / "src" / "main" / "java" / "com" / "example" / "lastbiscuit" / "LastBiscuit.java")
moves = ["two", "2", "both", "3", "one", "1", "two", "1", "both", "2"]
pid, fd = pty.fork()
if pid == 0:
    os.execvp("java", ["java", GAME])
out = b""
mi = 0
deadline = time.time() + 30
while time.time() < deadline:
    r, _, _ = select.select([fd], [], [], 0.5)
    if r:
        try:
            chunk = os.read(fd, 4096)
        except OSError:
            break
        if not chunk:
            break
        out += chunk
        text = out.decode(errors="ignore")
        if (text.endswith("? ") or text.endswith("? \r\n") or text.rstrip().endswith("?")) and mi < len(moves):
            time.sleep(0.05)
            os.write(fd, (moves[mi] + "\n").encode())
            mi += 1
    else:
        try:
            wpid, status = os.waitpid(pid, os.WNOHANG)
            if wpid:
                break
        except ChildProcessError:
            break
text = out.decode(errors="ignore").replace("\r\n", "\n").replace("\r", "")
lines = [l for l in text.split("\n") if "Picked up" not in l]
DATA.mkdir(parents=True, exist_ok=True)
(DATA / "lastbiscuit.txt").write_text("\n".join(lines))
print("\n".join(lines))
