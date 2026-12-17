import os

ENTRY = """// main.mjs: one pass, whole lines, first kept. Header is line 1, so
// the same Set prints it once unchanged; split on \\n only, keeping
// any \\r, so CRLF rows stay byte-identical.
import * as fs from 'node:fs';
const file = fs.readdirSync('/input').find(f => f.endsWith('.in'));
const lines = fs.readFileSync('/input/' + file, 'utf8').split('\\n');
if (lines.at(-1) === '') lines.pop(); // ignore one trailing empty line
const seen = new Set(), out = [];
for (const row of lines) {
  const n = seen.size;
  seen.add(row); // one lookup: size grows only if the row is new
  if (seen.size > n) out.push(row);
}
fs.mkdirSync('/output', { recursive: true });
fs.writeFileSync('/output/' + file.slice(0, -3) + '.out',
  out.length ? out.join('\\n') + '\\n' : '');
"""

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(ENTRY)
