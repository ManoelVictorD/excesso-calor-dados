// Gate de acessibilidade: axe-core real sobre docs/index.html via jsdom.
// Contraste fica fora do jsdom (sem layout) e e conferido nas capturas.
import { readFileSync } from "node:fs";
import { createRequire } from "node:module";
import { join } from "node:path";

const require = createRequire(join(process.cwd(), "tools-axe", "package.json"));
const { JSDOM } = require("jsdom");
const axe = require("axe-core");
const html = readFileSync("docs/index.html", "utf8");
const dom = new JSDOM(html, { url: "https://exemplo.local/" });
const resultado = await axe.run(dom.window.document.documentElement, {
  rules: { "color-contrast": { enabled: false } },
});
const graves = resultado.violations.filter((v) =>
  ["critical", "serious"].includes(v.impact));
if (graves.length) {
  console.error("axe: violacoes critical/serious:", graves.map((v) => v.id).join(", "));
  process.exit(1);
}
console.log("axe: 0 violacoes critical/serious;", resultado.violations.length, "menores");
