/**
 * The counter of the Elm guide's "Buttons": a count, and a button either side
 * of it, one to decrement it and one to increment it.
 */

import * as tea from "./tea/tea.ts";

/** The "+" button was clicked. */
export class Increment {}

/** The "-" button was clicked. */
export class Decrement {}

export type Message = Increment | Decrement;

/** A button labelled `label`: a click on it gives `clicked`. */
export class Button {
  readonly label: string;
  readonly clicked: Message;

  constructor(label: string, clicked: Message) {
    this.label = label;
    this.clicked = clicked;
  }
}

export class Counter implements tea.Machine<number, Message, readonly [Button, number, Button]> {
  init(): number {
    return 0;
  }

  update(count: number, message: Message): tea.Next<number> {
    if (message instanceof Increment) return [count + 1, []];
    else return [count - 1, []];
  }

  subscriptions(_count: number): readonly tea.Each<Message>[] {
    return [new tea.Each(Increment), new tea.Each(Decrement)];
  }

  view(count: number): readonly [Button, number, Button] {
    return [new Button("-", new Decrement()), count, new Button("+", new Increment())];
  }
}
