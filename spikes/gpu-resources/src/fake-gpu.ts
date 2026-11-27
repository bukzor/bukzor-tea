// A fake of the slice of WebGPU that program 2 touches. Every call that
// matters is appended to `log`, so tests can assert on what reached the GPU.

export type FakeGpu = {
  gpu: GPU;
  context: GPUCanvasContext;
  log: string[];
  /** Resolve the current device's `lost` promise, as a driver reset would. */
  loseDevice: () => void;
  /** Make the next `requestAdapter` resolve to null (no adapter). */
  failNextAdapter: () => void;
  liveDevices: () => number;
};

export function fakeGpu(): FakeGpu {
  const log: string[] = [];
  let serial = 0;
  let failNext = false;
  const live = new Set<{ lose: (reason: GPUDeviceLostReason) => void }>();
  let current: { lose: (reason: GPUDeviceLostReason) => void } | undefined;

  const makeDevice = (): GPUDevice => {
    const id = ++serial;
    let lose!: (info: GPUDeviceLostInfo) => void;
    const lost = new Promise<GPUDeviceLostInfo>((r) => (lose = r));
    let dead = false;
    const entry = {
      lose(reason: GPUDeviceLostReason) {
        if (dead) return;
        dead = true;
        live.delete(entry);
        lose({ reason, message: reason } as GPUDeviceLostInfo);
      },
    };
    live.add(entry);
    current = entry;
    const guard = (what: string) => {
      // WebGPU makes calls on a lost device silent no-ops; record them instead.
      if (dead) log.push(`device${id}.afterLoss ${what}`);
    };
    const device = {
      label: `device${id}`,
      lost,
      destroy() {
        log.push(`device${id}.destroy`);
        entry.lose("destroyed");
      },
      createShaderModule: () => (guard("shader"), {}),
      createRenderPipeline() {
        guard("pipeline");
        log.push(`device${id}.createRenderPipeline`);
        return { label: `pipeline${id}`, getBindGroupLayout: () => ({}) };
      },
      createBuffer() {
        guard("buffer");
        return { destroy() {} };
      },
      createBindGroup: () => (guard("bindGroup"), {}),
      queue: {
        writeBuffer(_b: unknown, _o: number, data: Float32Array) {
          guard("writeBuffer");
          log.push(`device${id}.writeBuffer ${Array.from(data).join(",")}`);
        },
        submit() {
          guard("submit");
          log.push(`device${id}.submit`);
        },
      },
      createCommandEncoder() {
        guard("encoder");
        return {
          beginRenderPass: () => ({
            setPipeline() {},
            setBindGroup() {},
            draw() {},
            end() {},
          }),
          finish: () => ({}),
        };
      },
    };
    return device as unknown as GPUDevice;
  };

  const gpu = {
    async requestAdapter() {
      await Promise.resolve();
      if (failNext) return ((failNext = false), null);
      return { requestDevice: async () => makeDevice() };
    },
    getPreferredCanvasFormat: () => "bgra8unorm",
  } as unknown as GPU;

  const context = {
    configure(c: GPUCanvasConfiguration) {
      log.push(`context.configure ${(c.device as { label: string }).label}`);
    },
    unconfigure() {
      log.push("context.unconfigure");
    },
    getCurrentTexture: () => ({ createView: () => ({}) }),
  } as unknown as GPUCanvasContext;

  return {
    gpu,
    context,
    log,
    loseDevice: () => current?.lose("unknown"),
    failNextAdapter: () => void (failNext = true),
    liveDevices: () => live.size,
  };
}

/** Let pending promise callbacks run. */
export const settle = () => new Promise<void>((r) => setImmediate(r));
