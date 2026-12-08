// The page, driven headless: a key-down reaches a drawn frame, frames run only
// while running, and the browser keeps what is not the page's. Needs
// Playwright's Chromium (`pnpm exec playwright-core install chromium`) and a
// WebGPU adapter. Run by `pnpm page:check`.
import assert from "node:assert/strict";
import { after, before, test } from "node:test";
import { fileURLToPath } from "node:url";

import { type Browser, chromium, type Page } from "playwright-core";
import { createServer, type ViteDevServer } from "vite";

import { BINDINGS, Help } from "../src/canvas.ts";

declare global {
  interface Window {
    /** The animation-frame callbacks the page has run. */
    frameCallbacks: number;
    /** Every key-down at the window, in order, seen before the page's listener. */
    keyDowns: KeyboardEvent[];
  }
}

let server: ViteDevServer;
let browser: Browser;
let page: Page;
const errors: string[] = [];

before(async () => {
  const root = fileURLToPath(new URL("..", import.meta.url));
  server = await createServer({ root, logLevel: "error", server: { port: 0 } });
  await server.listen();
  // WebGPU on SwiftShader's Vulkan: with the default flags a headless WebGPU
  // canvas draws, but its pixels never reach a screenshot.
  const webgpu = ["--enable-unsafe-webgpu", "--enable-features=Vulkan", "--use-vulkan=swiftshader", "--use-angle=vulkan"];
  browser = await chromium.launch({ args: webgpu });
  page = await browser.newPage();
  // Watches the page without its help: counts its animation-frame callbacks,
  // and keeps each key-down, whose `defaultPrevented` is read once it is handled.
  await page.addInitScript(() => {
    const request = window.requestAnimationFrame.bind(window);
    window.frameCallbacks = 0;
    window.requestAnimationFrame = (f) => request((t) => (window.frameCallbacks++, f(t)));
    window.keyDowns = [];
    window.addEventListener("keydown", (event) => window.keyDowns.push(event), { capture: true });
  });
  page.on("pageerror", (error) => errors.push(error.message));
  page.on("console", (m) => void (m.type() === "error" && errors.push(m.text())));
  await page.goto(new URL("page/", server.resolvedUrls!.local[0]).href);
});

after(async () => {
  await browser?.close();
  await server?.close();
});

const status = async () => (await page.locator("#status").textContent()) ?? "";
const drawn = async () => Number((await status()).match(/^frame (\d+)/)?.[1]);
const time = async () => Number((await status()).match(/time (\d+) ms/)?.[1]);
const canvas = () => page.locator("canvas").screenshot();
const callbacks = () => page.evaluate(() => window.frameCallbacks);
const prevented = () => page.evaluate(() => window.keyDowns.at(-1)?.defaultPrevented);
const settle = () => page.waitForTimeout(300);

test("a key-down reaches a drawn frame, and frames run only while running", async () => {
  // A locator waits in its own world, so its polling requests no frame the page counts.
  await page.locator("#status", { hasText: /^frame/ }).waitFor();
  await settle();
  assert.equal(await drawn(), 1, "paused at time zero: one frame, then none");
  assert.equal(await callbacks(), 0, "paused: no animation frame is requested");

  await page.keyboard.press(" ");
  assert.equal(await prevented(), true, "a bound key's default is prevented");
  await settle();
  const running = await drawn();
  assert.ok(running > 5, `running: frames keep coming (${running})`);

  await page.keyboard.press(" ");
  const [paused, called] = [await drawn(), await callbacks()];
  await settle();
  assert.equal(await drawn(), paused, "paused: no frame is drawn");
  assert.equal(await callbacks(), called, "paused: no animation frame is requested");

  const before = await canvas();
  const shown = await time();
  await page.keyboard.press(".");
  await settle();
  assert.equal(await drawn(), paused + 1, "a step draws exactly one frame");
  assert.equal(await time(), shown + 16, "one frame on: 16 ms");
  assert.notDeepEqual(await canvas(), before, "the step changed the pixels");

  assert.ok(await page.locator("#help").isHidden());
  await page.keyboard.press("?");
  await settle();
  assert.ok(await page.locator("#help").isVisible(), "help opens while paused");
  assert.equal(await page.locator("#help").textContent(), new Help(BINDINGS).view("open")?.join("\n"));
  assert.equal(await drawn(), paused + 2, "and draws one frame");

  assert.deepEqual(errors, []);
});

test("the browser keeps a key that is not the page's", async () => {
  const drawnBefore = await drawn();
  await page.keyboard.press("x");
  assert.equal(await prevented(), false, "an unbound key's default is not prevented");

  await page.evaluate(() => document.body.append(document.createElement("input")));
  await page.locator("input").focus();
  await page.keyboard.press(".");
  await settle();
  assert.equal(await prevented(), false, "a key typed into an input is not prevented");
  assert.equal(await page.locator("input").inputValue(), ".", "and the input takes it");
  assert.equal(await drawn(), drawnBefore, "nor does it reach the canvas");

  assert.deepEqual(errors, []);
});
