// The page, driven headless: a key-down reaches a drawn frame, and frames run
// only while running. Needs Playwright's Chromium (`pnpm exec playwright-core
// install chromium`) and a WebGPU adapter. Run by `pnpm page:check`.
import assert from "node:assert/strict";
import { after, before, test } from "node:test";
import { fileURLToPath } from "node:url";

import { type Browser, chromium, type Page } from "playwright-core";
import { createServer, type ViteDevServer } from "vite";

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
  // Counts the animation-frame callbacks the page runs, without the page's help.
  await page.addInitScript(`{
    const request = window.requestAnimationFrame.bind(window);
    window.frameCallbacks = 0;
    window.requestAnimationFrame = (f) => request((t) => (window.frameCallbacks++, f(t)));
  }`);
  page.on("pageerror", (error) => errors.push(error.message));
  page.on("console", (m) => void (m.type() === "error" && errors.push(m.text())));
  await page.goto(new URL("page/", server.resolvedUrls!.local[0]).href);
});

after(async () => {
  await browser?.close();
  await server?.close();
});

const drawn = async () => Number(await page.locator("body").getAttribute("data-frames"));
const status = () => page.locator("#status").textContent();
const canvas = () => page.locator("canvas").screenshot();
const callbacks = async () => Number(await page.evaluate("window.frameCallbacks"));
const settle = () => page.waitForTimeout(300);

test("a key-down reaches a drawn frame, and frames run only while running", async () => {
  await page.waitForSelector("body[data-frames]");
  await settle();
  assert.equal(await drawn(), 1, "paused at time zero: one frame, then none");
  assert.equal(await callbacks(), 0, "paused: no animation frame is requested");

  await page.keyboard.press(" ");
  await settle();
  const running = await drawn();
  assert.ok(running > 5, `running: frames keep coming (${running})`);

  await page.keyboard.press(" ");
  const [paused, called] = [await drawn(), await callbacks()];
  await settle();
  assert.equal(await drawn(), paused, "paused: no frame is drawn");
  assert.equal(await callbacks(), called, "paused: no animation frame is requested");

  const before = await canvas();
  const time = Number((await status())!.match(/time (\d+) ms/)![1]);
  await page.keyboard.press(".");
  await settle();
  assert.equal(await drawn(), paused + 1, "a step draws exactly one frame");
  assert.match((await status())!, new RegExp(`time ${time + 16} ms`), "one frame on: 16 ms");
  assert.notDeepEqual(await canvas(), before, "the step changed the pixels");

  assert.ok(await page.locator("#help").isHidden());
  await page.keyboard.press("?");
  await settle();
  assert.ok(await page.locator("#help").isVisible(), "help opens while paused");
  assert.equal(await drawn(), paused + 2, "and draws one frame");

  assert.deepEqual(errors, []);
});
