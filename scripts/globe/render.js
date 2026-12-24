// Renderiza o globo quadro a quadro (WebGL por software no Chromium headless).
// Uso: node render.js [fps] [segundos]   → frames/f0000.jpg …
const { chromium } = require("playwright");
const http = require("http"), fs = require("fs"), path = require("path");

const FPS = +(process.argv[2] || 20), LOOP = +(process.argv[3] || 32);
const W = 800, H = 720;                     // 2x do card de 400×360
const root = __dirname, out = path.join(root, "frames");
const types = { ".html": "text/html", ".js": "text/javascript", ".json": "application/json" };

const server = http.createServer((req, res) => {
  const f = path.join(root, decodeURIComponent(req.url.split("?")[0]));
  if (!f.startsWith(root) || !fs.existsSync(f)) { res.writeHead(404); return res.end(); }
  res.writeHead(200, { "Content-Type": types[path.extname(f)] || "application/octet-stream" });
  fs.createReadStream(f).pipe(res);
}).listen(0, async () => {
  fs.rmSync(out, { recursive: true, force: true }); fs.mkdirSync(out);
  const b = await chromium.launch({ args: ["--use-angle=swiftshader", "--enable-unsafe-swiftshader", "--ignore-gpu-blocklist"] });
  const p = await b.newPage({ viewport: { width: W, height: H } });
  p.on("pageerror", e => console.error(e.message));
  await p.goto(`http://localhost:${server.address().port}/globe.html?w=${W}&h=${H}&loop=${LOOP}`);
  await p.waitForFunction("window.READY === true", null, { timeout: 180000 });
  const mask = await p.evaluate(() => { window.renderMask(0); return document.querySelector("canvas").toDataURL("image/png"); });
  fs.writeFileSync(path.join(out, "mask-globe.png"), Buffer.from(mask.split(",")[1], "base64"));
  const n = Math.round(FPS * LOOP);
  for (let i = 0; i < n; i++) {
    const url = await p.evaluate(t => { window.renderAt(t); return document.querySelector("canvas").toDataURL("image/jpeg", .96); }, i / FPS);
    fs.writeFileSync(path.join(out, `f${String(i).padStart(4, "0")}.jpg`), Buffer.from(url.split(",")[1], "base64"));
    if (i % 100 === 0) console.log(`quadro ${i}/${n}`);
  }
  await b.close(); server.close();
  console.log(`${n} quadros em ${out}`);
});
