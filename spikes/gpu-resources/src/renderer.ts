// WebGPU plumbing shared by both candidates: acquire a device, build the one
// pipeline program 2 needs, and draw a scene. Nothing here knows about the core.

import type { Source } from "./core.ts";

/** Everything a frame needs, as data. */
export type Scene = { angle: number; hue: number };

export type Gpu = {
  device: GPUDevice;
  draw: (scene: Scene) => void;
};

const WGSL = `
@group(0) @binding(0) var<uniform> u: vec2f;
@vertex fn vs(@builtin(vertex_index) i: u32) -> @builtin(position) vec4f {
  let a = u.x + f32(i) * 2.0944;
  return vec4f(cos(a), sin(a), 0.0, 1.0);
}
@fragment fn fs() -> @location(0) vec4f { return vec4f(u.y, 0.5, 1.0 - u.y, 1.0); }
`;

export async function acquire(gpu: GPU, context: GPUCanvasContext): Promise<Gpu> {
  const adapter = await gpu.requestAdapter();
  if (!adapter) throw new Error("no WebGPU adapter");
  const device = await adapter.requestDevice();
  const format = gpu.getPreferredCanvasFormat();
  context.configure({ device, format });
  const module = device.createShaderModule({ code: WGSL });
  const pipeline = device.createRenderPipeline({
    layout: "auto",
    vertex: { module },
    fragment: { module, targets: [{ format }] },
  });
  const uniforms = device.createBuffer({
    size: 8,
    usage: GPUBufferUsage_UNIFORM | GPUBufferUsage_COPY_DST,
  });
  const bindGroup = device.createBindGroup({
    layout: pipeline.getBindGroupLayout(0),
    entries: [{ binding: 0, resource: { buffer: uniforms } }],
  });
  const draw = (scene: Scene) => {
    device.queue.writeBuffer(uniforms, 0, new Float32Array([scene.angle, scene.hue]));
    const encoder = device.createCommandEncoder();
    const pass = encoder.beginRenderPass({
      colorAttachments: [
        { view: context.getCurrentTexture().createView(), loadOp: "clear", storeOp: "store" },
      ],
    });
    pass.setPipeline(pipeline);
    pass.setBindGroup(0, bindGroup);
    pass.draw(3);
    pass.end();
    device.queue.submit([encoder.finish()]);
  };
  return { device, draw };
}

// The GPUBufferUsage global does not exist in Node; its values are fixed by the spec.
const GPUBufferUsage_COPY_DST = 0x0008;
const GPUBufferUsage_UNIFORM = 0x0040;

/** The frame source of Addendum A.2, with the scheduler injected for tests. */
export type FrameSub = { type: "frame"; reply: string };
export const frameSource =
  (
    raf: (cb: (t: number) => void) => number,
    caf: (id: number) => void,
  ): Source<FrameSub, { time: number }> =>
  (_sub, reply) => {
    let id = raf(function tick(time) {
      id = raf(tick);
      reply({ time });
    });
    return () => caf(id);
  };

/** A manual animation-frame scheduler: `tick()` runs one frame. */
export function fakeRaf() {
  let next = 1;
  let time = 0;
  const pending = new Map<number, (t: number) => void>();
  return {
    raf: (cb: (t: number) => void) => (pending.set(next, cb), next++),
    caf: (id: number) => void pending.delete(id),
    tick() {
      time += 16;
      const due = [...pending.values()];
      pending.clear();
      for (const cb of due) cb(time);
    },
    pending: () => pending.size,
  };
}
