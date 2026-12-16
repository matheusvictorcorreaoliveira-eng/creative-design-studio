#!/usr/bin/env node
// Renderiza HTML ou SVG em PNG/JPG no tamanho exato, via Chrome headless (CDP).
// Sem dependências: Node >= 22 e Google Chrome (ou CHROME_PATH).
import { spawn } from "node:child_process";
import { existsSync, mkdtempSync, readFileSync, writeFileSync, rmSync, mkdirSync } from "node:fs";
import { tmpdir } from "node:os";
import { join, resolve, dirname, extname } from "node:path";
import { pathToFileURL, fileURLToPath } from "node:url";

const AJUDA = `uso: renderizar.mjs <entrada.html|svg> <saida.png|jpg> (--formato feed|stories | --tamanho LxA)
  --zona feed|stories|ads|nenhuma   zona segura para [data-critico] (padrão: a do formato)
  --sobrescrever                    permite substituir a saída
Saída 0: ok. 2: renderizado com problemas (ver AVISO). 1: falha.`;

const args = process.argv.slice(2);
if (args.includes("--help") || args.includes("-h")) { console.log(AJUDA); process.exit(0); }
const opt = (n) => { const i = args.indexOf(n); return i < 0 ? null : args.splice(i, 2)[1]; };
const flag = (n) => { const i = args.indexOf(n); if (i < 0) return false; args.splice(i, 1); return true; };
const falhar = (m) => { console.error("ERRO: " + m); process.exit(1); };

const cfg = JSON.parse(readFileSync(join(dirname(fileURLToPath(import.meta.url)), "formatos.json"), "utf8"));
const formato = opt("--formato"), tamanho = opt("--tamanho"), zonaOpt = opt("--zona");
const sobrescrever = flag("--sobrescrever");
const [entrada, saida] = args;
if (!entrada || !saida) falhar(AJUDA);
if (formato && !cfg.formatos[formato]) falhar(`formato desconhecido: ${formato}`);
let largura, altura;
if (formato) ({ largura, altura } = cfg.formatos[formato]);
else if (/^\d+x\d+$/.test(tamanho || "")) [largura, altura] = tamanho.split("x").map(Number);
else falhar("informe --formato ou --tamanho LxA");
const nomeZona = zonaOpt || (formato ? cfg.formatos[formato].zona : "nenhuma");
const zona = nomeZona === "nenhuma" ? null : cfg.zonas[nomeZona];
if (nomeZona !== "nenhuma" && !zona) falhar(`zona desconhecida: ${nomeZona}`);
if (nomeZona === "ads" && Math.abs(altura / largura - 16 / 9) > 0.01) falhar("zona ads vale só para 9:16; em 4:5 use a zona feed");
const ext = extname(saida).toLowerCase();
if (![".png", ".jpg", ".jpeg"].includes(ext)) falhar("saída deve ser .png ou .jpg");
if (!existsSync(entrada)) falhar(`entrada não encontrada: ${entrada}`);
if (existsSync(saida) && !sobrescrever) falhar(`já existe: ${saida} (use nova versão ou --sobrescrever)`);

const chrome = [process.env.CHROME_PATH,
  "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
  "/Applications/Chromium.app/Contents/MacOS/Chromium",
  "/usr/bin/google-chrome", "/usr/bin/chromium"].find((p) => p && existsSync(p));
if (!chrome) falhar("Chrome não encontrado; defina CHROME_PATH");
if (typeof WebSocket === "undefined") falhar("requer Node 22 ou superior");

const perfil = mkdtempSync(join(tmpdir(), "cds-render-"));
const proc = spawn(chrome, ["--headless=new", "--remote-debugging-port=0", `--user-data-dir=${perfil}`,
  "--no-first-run", "--hide-scrollbars", "--force-color-profile=srgb", "--allow-file-access-from-files",
  "about:blank"], { stdio: "ignore" });
const dormir = (ms) => new Promise((r) => setTimeout(r, ms));
const limite = (p, ms, oque) => Promise.race([p, dormir(ms).then(() => { throw new Error("tempo esgotado: " + oque); })]);

let ws, codigo = 1;
try {
  const arquivoPorta = join(perfil, "DevToolsActivePort");
  let porta;
  for (let i = 0; i < 150 && !porta; i++) {
    if (existsSync(arquivoPorta)) porta = readFileSync(arquivoPorta, "utf8").split("\n")[0];
    if (!porta) await dormir(100);
  }
  if (!porta) throw new Error("Chrome não iniciou");
  let pagina;
  for (let i = 0; i < 50 && !pagina; i++) {
    pagina = (await (await fetch(`http://127.0.0.1:${porta}/json/list`)).json()).find((t) => t.type === "page");
    if (!pagina) await dormir(100);
  }
  ws = new WebSocket(pagina.webSocketDebuggerUrl);
  await new Promise((ok, no) => { ws.onopen = ok; ws.onerror = no; });
  let id = 0; const pendentes = new Map(), eventos = new Map();
  ws.onmessage = (e) => {
    const m = JSON.parse(e.data);
    if (m.id) { const p = pendentes.get(m.id); if (!p) return; pendentes.delete(m.id); m.error ? p.no(new Error(m.error.message)) : p.ok(m.result); }
    else eventos.get(m.method)?.(m.params);
  };
  const cdp = (method, params = {}) => new Promise((ok, no) => { pendentes.set(++id, { ok, no }); ws.send(JSON.stringify({ id, method, params })); });

  await cdp("Page.enable");
  await cdp("Emulation.setDeviceMetricsOverride", { width: largura, height: altura, deviceScaleFactor: 1, mobile: false });
  const carregou = new Promise((r) => eventos.set("Page.loadEventFired", r));
  const nav = await cdp("Page.navigate", { url: pathToFileURL(resolve(entrada)).href });
  if (nav.errorText) throw new Error(nav.errorText);
  await limite(carregou, 30000, "carregamento");

  const inspecao = `(async (zona, W, H) => {
    const avisos = [];
    // força o carregamento das fontes declaradas, para que falhas apareçam
    await Promise.all([...document.fonts].map(f => f.load().catch(() => {})));
    await document.fonts.ready;
    for (const f of document.fonts) if (f.status === "error") avisos.push("fonte não carregou: " + f.family + " " + f.weight);
    const urls = new Set();
    for (const el of document.querySelectorAll("*")) {
      for (const pseudo of [null, "::before", "::after"]) {
        const bg = getComputedStyle(el, pseudo).backgroundImage;
        for (const m of bg.matchAll(/url\\("(.*?)"\\)/g)) urls.add(m[1]);
      }
      if (el.tagName === "IMG") urls.add(el.currentSrc || el.src);
      if (el.tagName.toLowerCase() === "image") urls.add(new URL(el.getAttribute("href") || el.getAttribute("xlink:href"), document.baseURI).href);
    }
    await Promise.all([...urls].filter(Boolean).map(u => new Promise(r => {
      const i = new Image(); i.onload = () => r(); i.onerror = () => { avisos.push("imagem não carregou: " + u.slice(0, 160)); r(); }; i.src = u; })));
    for (const img of document.images) await img.decode().catch(() => {});
    // fonte local ausente cai em substituta sem erro: compara medidas com duas reservas diferentes
    const genericas = new Set(["serif","sans-serif","monospace","cursive","fantasy","system-ui","ui-serif","ui-sans-serif","ui-monospace","ui-rounded","math","emoji","-apple-system","blinkmacsystemfont","inherit","initial"]);
    const limpa = s => s.trim().replace(/^["']|["']$/g, "");
    const declaradas = new Set([...document.fonts].map(f => limpa(f.family).toLowerCase()));
    const tela = document.createElementNS("http://www.w3.org/1999/xhtml", "canvas").getContext("2d");
    const amostra = "mmmmmmwwwiil1 ÁÇãõé 0123456789 &@";
    const largura = f => { tela.font = "72px " + f; return tela.measureText(amostra).width; };
    const vistas = new Set();
    const conferirFonte = familia => {
      const nome = limpa(familia.split(",")[0]), chave = nome.toLowerCase();
      if (!nome || chave.startsWith("-webkit-") || genericas.has(chave) || declaradas.has(chave) || vistas.has(chave)) return;
      vistas.add(chave);
      const q = JSON.stringify(nome);
      if (["monospace", "serif"].every(r => Math.abs(largura(q + ", " + r) - largura(r)) < .01)) avisos.push("fonte indisponível, substituída: " + nome);
    };
    // imagem de pixels exibida acima da resolução própria
    const medir = u => new Promise(r => { const i = new Image(); i.onload = () => r([i.naturalWidth, i.naturalHeight]); i.onerror = () => r(null); i.src = u; });
    const acusadas = new Set();
    const ampliou = (u, k) => { if (k > 1.1 && !acusadas.has(u)) { acusadas.add(u); avisos.push("imagem ampliada " + Math.round(k * 100) + "% da resolução: " + u.split("/").pop().slice(0, 80)); } };
    const vetor = u => /\\.svg([?#]|$)/i.test(u) || u.startsWith("data:image/svg");
    // escala aplicada por transformações próprias e dos ancestrais (rotação não conta)
    const escalas = el => { let x = 1, y = 1; for (let e = el; e; e = e.parentElement) { const tr = getComputedStyle(e).transform; if (tr && tr !== "none") { const m = new DOMMatrix(tr); x *= Math.hypot(m.a, m.b); y *= Math.hypot(m.c, m.d); } } return [x, y]; };
    const px = v => parseFloat(v) || 0;
    for (const el of document.querySelectorAll("*")) {
      if (/^(style|script|title|defs|head|meta|link)$/i.test(el.tagName)) continue;
      const visivel = el.getClientRects().length > 0;
      if (!visivel) continue;
      const cs = getComputedStyle(el), tag = el.tagName.toLowerCase();
      if ([...el.childNodes].some(n => n.nodeType === 3 && n.textContent.trim()) || ((tag === "input" || tag === "textarea") && (el.value || el.placeholder))) conferirFonte(cs.fontFamily);
      for (const pseudo of ["::before", "::after"]) {
        const ps = getComputedStyle(el, pseudo);
        if (/^["'].*[^\\s"'].*["']$/.test(ps.content)) conferirFonte(ps.fontFamily);
      }
      if (tag === "img" || tag === "image") {
        const u = tag === "img" ? (el.currentSrc || el.src) : new URL(el.getAttribute("href") || el.getAttribute("xlink:href"), document.baseURI).href;
        const n = u && !vetor(u) ? await medir(u) : null;
        if (n) {
          let w, h;
          if (tag === "img") {
            const [ex, ey] = escalas(el);
            w = (el.clientWidth - px(cs.paddingLeft) - px(cs.paddingRight)) * ex; h = (el.clientHeight - px(cs.paddingTop) - px(cs.paddingBottom)) * ey;
          } else { const caixa = el.getBBox(), m = el.getScreenCTM(); w = caixa.width * Math.hypot(m.a, m.b); h = caixa.height * Math.hypot(m.c, m.d); }
          const a = w / n[0], b = h / n[1], ajuste = tag === "img" ? cs.objectFit : (el.getAttribute("preserveAspectRatio") || "");
          const k = ajuste === "none" ? 1 : ajuste === "scale-down" ? Math.min(1, a, b)
            : (ajuste === "contain" || (tag === "image" && !/slice|^none/.test(ajuste))) ? Math.min(a, b) : Math.max(a, b);
          ampliou(u, k);
        }
      }
      for (const pseudo of [null, "::before", "::after"]) {
        const fs = pseudo ? getComputedStyle(el, pseudo) : cs;
        if (pseudo && fs.content === "none") continue;
        const camadas = fs.backgroundImage.split(/,(?![^(]*\\))/), tamanhos = fs.backgroundSize.split(",");
        const [ex, ey] = escalas(el);
        const lw = (pseudo ? px(fs.width) || el.offsetWidth : el.offsetWidth || el.getBoundingClientRect().width), lh = (pseudo ? px(fs.height) || el.offsetHeight : el.offsetHeight || el.getBoundingClientRect().height);
        for (let c = 0; c < camadas.length; c++) {
          const m = camadas[c].match(/url\\("(.*?)"\\)/); if (!m || vetor(m[1])) continue;
          const n = await medir(m[1]); if (!n) continue;
          const t = (tamanhos[c % tamanhos.length] || "auto").trim(), a = lw * ex / n[0], b = lh * ey / n[1];
          let k = Math.max(ex, ey);
          if (t === "cover") k = Math.max(a, b); else if (t === "contain") k = Math.min(a, b);
          else { const [x, y] = t.split(" "); const parte = (v, total, nat, e) => !v || v === "auto" ? null : (v.endsWith("%") ? total * parseFloat(v) / 100 : parseFloat(v)) * e / nat;
            const ks = [parte(x, lw, n[0], ex), parte(y, lh, n[1], ey)].filter(v => v !== null); if (ks.length) k = Math.max(...ks); }
          ampliou(m[1], k);
        }
      }
    }
    const criticos = [...document.querySelectorAll("[data-critico]")];
    for (const el of criticos) {
      const n = el.getAttribute("data-critico") || el.tagName, r = el.getBoundingClientRect();
      if (!r.width || !r.height) { avisos.push(n + ": invisível ou sem área"); continue; }
      const z = zona || { topo: 0, base: 0, laterais: 0 };
      const fora = [];
      if (r.top < z.topo - 1) fora.push("topo");
      if (r.bottom > H - z.base + 1) fora.push("base");
      if (r.left < z.laterais - 1) fora.push("esquerda");
      if (r.right > W - z.laterais + 1) fora.push("direita");
      if (fora.length) avisos.push(n + ": fora da zona segura (" + fora.join(", ") + ")");
      if (el.clientWidth && (el.scrollWidth > el.clientWidth + 2 || el.scrollHeight > el.clientHeight + Math.max(4, parseFloat(getComputedStyle(el).fontSize) * 0.25)))
        avisos.push(n + ": conteúdo estoura a caixa (confira visualmente)");
    }
    const svg = document.documentElement.tagName.toLowerCase() === "svg";
    if (!svg && !criticos.length) avisos.push("nenhum [data-critico] marcado: zonas seguras não verificadas");
    await new Promise(r => requestAnimationFrame(() => requestAnimationFrame(r)));
    return avisos;
  })(${JSON.stringify(zona)}, ${largura}, ${altura})`;
  const r = await limite(cdp("Runtime.evaluate", { expression: inspecao, awaitPromise: true, returnByValue: true }), 45000, "fontes/imagens");
  if (r.exceptionDetails) throw new Error("inspeção falhou: " + r.exceptionDetails.text);
  const avisos = r.result.value;

  const jpg = ext !== ".png";
  const shot = await cdp("Page.captureScreenshot", { format: jpg ? "jpeg" : "png", ...(jpg ? { quality: 95 } : {}),
    clip: { x: 0, y: 0, width: largura, height: altura, scale: 1 } });
  mkdirSync(dirname(resolve(saida)), { recursive: true });
  writeFileSync(saida, Buffer.from(shot.data, "base64"));
  console.log(`OK ${saida} (${largura}x${altura}, zona: ${nomeZona})`);
  for (const a of avisos) console.log("AVISO " + a);
  codigo = avisos.length ? 2 : 0;
} catch (e) {
  console.error("ERRO: " + (e.message || e));
} finally {
  const saiu = proc.exitCode !== null ? Promise.resolve() : new Promise((r) => proc.once("exit", r));
  // fechamento limpo encerra também os subprocessos que escrevem no perfil
  if (ws?.readyState === WebSocket.OPEN) ws.send(JSON.stringify({ id: 999999, method: "Browser.close" }));
  else proc.kill();
  await Promise.race([saiu, dormir(5000)]);
  if (proc.exitCode === null) proc.kill("SIGKILL");
  ws?.close();
  try { rmSync(perfil, { recursive: true, force: true, maxRetries: 10, retryDelay: 200 }); }
  catch { console.error("(perfil temporário não removido: " + perfil + ")"); }
  process.exit(codigo);
}
