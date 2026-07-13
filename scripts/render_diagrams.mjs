// Render every ```yappy diagram in content/ to app/diagrams/<chapter-name>.svg,
// via the yappy app driven headlessly (window.Yappy.importDSL -> exportSVG).
//
// Prereq: yappy vite server running.
//   cd /home/rajesh/work/algo/yappy && npx vite --port 5173 --strictPort
// Run:
//   node scripts/render_diagrams.mjs            # render any missing SVGs
//   node scripts/render_diagrams.mjs --force    # re-render all
//
// SVGs are committed so the static site never needs yappy at serve time.

import { readFileSync, writeFileSync, readdirSync, statSync, mkdirSync, existsSync } from "node:fs";
import { join, dirname } from "node:path";
import { fileURLToPath, pathToFileURL } from "node:url";

const ROOT = join(dirname(fileURLToPath(import.meta.url)), "..");
const CONTENT = join(ROOT, "content");
const OUT_DIR = join(ROOT, "app", "diagrams");
const URL = process.env.YAPPY_URL || "http://localhost:5173";
const FORCE = process.argv.includes("--force");
const PW = process.env.PLAYWRIGHT_PATH ||
  "/home/rajesh/work/algo/yappy/node_modules/playwright/index.js";

// --- collect every yappy fence, named per chapter like the Python extractor ---
function walk(dir) {
  const out = [];
  for (const name of readdirSync(dir)) {
    const p = join(dir, name);
    if (statSync(p).isDirectory()) out.push(...walk(p));
    else if (name.endsWith(".md")) out.push(p);
  }
  return out;
}
// must match katalib.slugify exactly
const slugify = (s) => (s || "").toLowerCase().replace(/[^a-z0-9]+/g, "-").replace(/^-+|-+$/g, "") || "item";
const FENCE = /^```(?:yappy|ysl)\n([\s\S]*?)^```/gm;
const diagrams = new Map(); // name -> source
for (const file of walk(CONTENT)) {
  const md = readFileSync(file, "utf8");
  const idm = md.match(/^id:\s*"?([^"\n]+)"?\s*$/m);
  const prefix = idm ? idm[1].trim() : "diagram";
  const seen = {};
  let m;
  while ((m = FENCE.exec(md))) {
    const source = m[1].replace(/\n+$/, "");                 // matches Python rstrip("\n")
    const t = source.match(/^title:\s*(.+)$/m);
    const base = slugify(t ? t[1].trim() : "") || "diagram";
    let name = `${prefix}-${base}`;
    seen[name] = (seen[name] || 0) + 1;
    if (seen[name] > 1) name = `${name}-${seen[name]}`;
    diagrams.set(name, source);
  }
}
if (diagrams.size === 0) { console.log("no ```yappy diagrams found."); process.exit(0); }
mkdirSync(OUT_DIR, { recursive: true });

const todo = [...diagrams].filter(([n]) => FORCE || !existsSync(join(OUT_DIR, `${n}.svg`)));
console.log(`${diagrams.size} diagram(s); ${todo.length} to render${FORCE ? " (force)" : ""}.`);
if (todo.length === 0) process.exit(0);

// --- attribution footer, baked into the SVG (survives every re-render) ---
const FOOTER_H = 34, FOOTER_FONT = 12;
const FOOTER_TEXT = "Made with yappydraw.com by Algorisys Technologies";
function addFooter(svg) {
  const tag = svg.match(/<svg[^>]*>/)?.[0];
  const vb = tag?.match(/viewBox="\s*([\d.eE+-]+)\s+([\d.eE+-]+)\s+([\d.eE+-]+)\s+([\d.eE+-]+)\s*"/);
  if (!tag || !vb) return svg;
  const minX = +vb[1], minY = +vb[2], w = +vb[3], h = +vb[4];
  const footerW = FOOTER_TEXT.length * FOOTER_FONT * 0.55;
  const newW = Math.max(w, footerW + 24);
  const newMinX = minX - (newW - w) / 2;
  const newH = h + FOOTER_H;
  const newTag = tag
    .replace(/viewBox="[^"]*"/, `viewBox="${newMinX} ${minY} ${newW} ${newH}"`)
    .replace(/width="[^"]*"/, `width="${newW}"`)
    .replace(/height="[^"]*"/, `height="${newH}"`);
  const footer =
    `<text x="${newMinX + newW / 2}" y="${minY + h + FOOTER_H * 0.6}" text-anchor="middle" ` +
    `font-family="Handlee, cursive" font-size="${FOOTER_FONT}" fill="#9aa4b0">${FOOTER_TEXT}</text>`;
  return svg.replace(tag, newTag).replace(/<\/svg>\s*$/, footer + "</svg>");
}

const pw = await import(pathToFileURL(PW).href);
const chromium = pw.chromium ?? pw.default?.chromium;
if (!chromium) throw new Error("could not load chromium from " + PW);

const browser = await chromium.launch();
const page = await browser.newPage({ viewport: { width: 1400, height: 1000 } });
page.on("pageerror", (e) => console.error("  page error:", e.message));
await page.goto(URL, { waitUntil: "domcontentloaded" });
await page.waitForFunction(() => typeof window.Yappy !== "undefined", { timeout: 30_000 });

let ok = 0, failed = 0;
for (const [name, source] of todo) {
  try {
    const raw = await page.evaluate((text) => {
      window.Yappy.clear();
      window.Yappy.importDSL(text);
      return window.Yappy.exportSVG(false);
    }, source);
    if (!raw || !raw.includes("<svg")) throw new Error("empty/invalid SVG");
    writeFileSync(join(OUT_DIR, `${name}.svg`), addFooter(raw));
    console.log(`  ✓ ${name}.svg`);
    ok++;
  } catch (e) {
    console.error(`  ✗ ${name} — ${e.message}`);
    failed++;
  }
}
await browser.close();
console.log(`\ndiagrams: ${ok} rendered, ${failed} failed`);
process.exit(failed ? 1 : 0);
