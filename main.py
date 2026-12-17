import os

# The entry text is a complete Node program (main.mjs) that deduplicates
# a CSV file: header once, exact duplicate rows dropped, order kept.
PROGRAM = """import { readFileSync, writeFileSync, readdirSync } from 'node:fs';
const inDir = process.env.MAKEFUN_INPUT_DIR || '/input';
const outDir = process.env.MAKEFUN_OUTPUT_DIR || '/output';
const name = readdirSync(inDir).find((f) => f.endsWith('.in'));
const text = readFileSync(inDir + '/' + name, 'utf8');
let out = '';
if (text) {
  const lines = text.split('\\n');
  // Drop the split artifact of a final newline, then one trailing
  // empty line if the file had one.
  if (lines[lines.length - 1] === '') lines.pop();
  if (lines.length > 1 && lines[lines.length - 1] === '') lines.pop();
  const seen = new Set();
  const kept = [lines[0]];
  for (let i = 1; i < lines.length; i++) {
    const row = lines[i];
    const size = seen.size;
    seen.add(row);
    if (seen.size !== size) kept.push(row);
  }
  out = kept.join('\\n') + '\\n';
}
writeFileSync(outDir + '/' + name.slice(0, -3) + '.out', out);
"""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(PROGRAM)


if __name__ == "__main__":
    main()
