// A device-owning adapter: the `gpu/device` source acquires a device, replies
// `ready` or `failed`, and destroys it in its stop function. `gpu/draw` reaches
// the device by the name carried as data; a per-run factory is only the scope
// in which the source and the handler share the map from name to device.
import { cmd, sub, type Desc, type Handler, type Source } from "../tea.ts";

export type Scene = { readonly angle: number };
export interface Device {
  draw(scene: Scene): void;
  destroy(): void;
}

export type DeviceEvent = { readonly kind: "ready" } | { readonly kind: "failed"; readonly error: string };
export interface DeviceSub extends Desc<DeviceEvent> {
  readonly type: "gpu/device";
  readonly canvas: string;
}
export interface Draw extends Desc<never> {
  readonly type: "gpu/draw";
  readonly canvas: string;
  readonly scene: Scene;
}

export const device = (canvas: string) => sub<DeviceSub>({ type: "gpu/device", canvas });
export const draw = (canvas: string, scene: Scene) => cmd<Draw>({ type: "gpu/draw", canvas, scene });

export const gpu = (acquire: () => Promise<Device>) => {
  const devices = new Map<string, Device>();
  const deviceSource: Source<DeviceSub, DeviceEvent> = ({ canvas }, reply) => {
    let stopped = false;
    acquire().then(
      (d) => {
        if (stopped) return d.destroy(); // arrived after stop
        devices.set(canvas, d);
        reply({ kind: "ready" });
      },
      (e: unknown) => stopped || reply({ kind: "failed", error: String(e) }),
    );
    return () => {
      stopped = true;
      devices.get(canvas)?.destroy();
      devices.delete(canvas);
    };
  };
  // A draw addressed to a name with no live device is dropped.
  const drawHandler: Handler<Draw, never> = ({ canvas, scene }) => devices.get(canvas)?.draw(scene);
  return {
    handlers: { "gpu/draw": drawHandler },
    sources: { "gpu/device": deviceSource },
  };
};
