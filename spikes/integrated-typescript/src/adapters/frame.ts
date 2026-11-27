// Stands in for @bukzor/tea-frame (SPEC A.2). Tests substitute a fake source.
import { sub, type Desc } from "../tea.ts";

export type Frame = { readonly time: number };
export interface FrameSub extends Desc<Frame> {
  readonly type: "frame";
}

export const frame = () => sub<FrameSub>({ type: "frame" });
