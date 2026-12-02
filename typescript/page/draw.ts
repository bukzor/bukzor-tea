// A fragment shader that makes time visible: shadertoy's default colors, and a
// white line that sweeps the width every four seconds. Its one uniform is time.

const WGSL = /* wgsl */ `
@group(0) @binding(0) var<uniform> time: f32;  // seconds

@vertex fn vs(@builtin(vertex_index) i: u32) -> @builtin(position) vec4f {
  let xy = vec2f(f32((i << 1u) & 2u), f32(i & 2u)) * 2.0 - 1.0;  // one triangle covers the canvas
  return vec4f(xy, 0.0, 1.0);
}

@group(0) @binding(1) var<uniform> size: vec2f;

@fragment fn fs(@builtin(position) p: vec4f) -> @location(0) vec4f {
  let uv = p.xy / size;
  let color = 0.5 + 0.5 * cos(time + uv.xyx + vec3f(0.0, 2.0, 4.0));
  let line = select(0.0, 1.0, abs(uv.x - fract(time / 4.0)) < 0.004);
  return vec4f(mix(color, vec3f(1.0), line), 1.0);
}
`;

/** Sets up WebGPU on `canvas`, and returns a function that draws one frame at `seconds`. */
export async function shader(canvas: HTMLCanvasElement): Promise<(seconds: number) => void> {
  const adapter = await navigator.gpu?.requestAdapter();
  if (!adapter) throw new Error("this browser has no WebGPU adapter");
  const device = await adapter.requestDevice();
  const format = navigator.gpu.getPreferredCanvasFormat();
  const context = canvas.getContext("webgpu");
  if (!context) throw new Error("failed getting a webgpu context");
  context.configure({ device, format });

  const module = device.createShaderModule({ code: WGSL });
  const pipeline = device.createRenderPipeline({
    layout: "auto",
    vertex: { module },
    fragment: { module, targets: [{ format }] },
  });
  const uniform = (bytes: number) =>
    device.createBuffer({ size: bytes, usage: GPUBufferUsage.UNIFORM | GPUBufferUsage.COPY_DST });
  const [time, size] = [uniform(4), uniform(8)];
  device.queue.writeBuffer(size, 0, new Float32Array([canvas.width, canvas.height]));
  const bindGroup = device.createBindGroup({
    layout: pipeline.getBindGroupLayout(0),
    entries: [
      { binding: 0, resource: { buffer: time } },
      { binding: 1, resource: { buffer: size } },
    ],
  });

  return (seconds) => {
    device.queue.writeBuffer(time, 0, new Float32Array([seconds]));
    const encoder = device.createCommandEncoder();
    const pass = encoder.beginRenderPass({
      colorAttachments: [{ view: context.getCurrentTexture().createView(), loadOp: "clear", storeOp: "store" }],
    });
    pass.setPipeline(pipeline);
    pass.setBindGroup(0, bindGroup);
    pass.draw(3);
    pass.end();
    device.queue.submit([encoder.finish()]);
  };
}
