import { readFileSync, statSync } from "node:fs";
import { gzipSync } from "node:zlib";
const budget = JSON.parse(readFileSync(new URL("./perf-budget.json", import.meta.url)));
let total = 0;
for (const arquivo of budget.arquivos) {
  const bytes = gzipSync(readFileSync(new URL("../" + arquivo, import.meta.url))).length;
  total += bytes;
  console.log(arquivo, bytes, "bytes gzip");
}
console.log("total", total, "de", budget.maximo_gzip_bytes);
if (total > budget.maximo_gzip_bytes) process.exit(1);
