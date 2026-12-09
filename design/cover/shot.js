// node shot.js page.html W H out.png
const puppeteer = require("puppeteer");
(async () => {
  const [, , file, w, h, out] = process.argv;
  const browser = await puppeteer.launch({ args: ["--no-sandbox", "--disable-dev-shm-usage", "--allow-file-access-from-files"] });
  const page = await browser.newPage();
  await page.setViewport({ width: Number(w), height: Number(h), deviceScaleFactor: 1 });
  await page.goto(`file://${file}`, { waitUntil: "load" });
  await page.evaluate(() => Promise.all([`600 16px StrataSerif`, `italic 16px StrataSerif`, `16px Lato`, `16px "DejaVu Sans Mono"`].map((f) => document.fonts.load(f))));
  await page.evaluate(() => document.fonts.ready);
  const missing = await page.evaluate(() => ["StrataSerif", "Lato", "DejaVu Sans Mono"].filter((f) => !document.fonts.check(`16px "${f}"`)));
  if (missing.length) console.log("fonts not loaded:", missing);
  await page.screenshot({ path: out });
  await browser.close();
})();
