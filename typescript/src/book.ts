/**
 * The book of the Elm guide's "HTTP": it gets the text of a book as it starts,
 * and shows that it is loading, that it failed, or the text.
 */

import * as tea from "./tea/tea.ts";
import * as web from "./web.ts";

export const URL: web.Url = "https://elm-lang.org/assets/public-opinion.txt";

export class Failure {}

export class Loading {}

export class Success {
  readonly full_text: string;

  constructor(full_text: string) {
    this.full_text = full_text;
  }
}

export type State = Failure | Loading | Success;
export type Message = tea.Started | web.Got | web.GetFailed;

export class Book implements tea.Machine<State, Message, string, web.Get> {
  init(): State {
    return new Loading();
  }

  update(state: State, message: Message): tea.Next<State, web.Get> {
    if (message instanceof tea.Started) return [state, [new web.Get(URL)]];
    else if (message instanceof web.Got) return [new Success(message.text), []];
    else return [new Failure(), []];
  }

  subscriptions(_state: State): readonly tea.Each<Message>[] {
    return [new tea.Each(tea.Started), new tea.Each(web.Got), new tea.Each(web.GetFailed)];
  }

  view(state: State): string {
    if (state instanceof Failure) return "I was unable to load your book.";
    else if (state instanceof Loading) return "Loading...";
    else return state.full_text;
  }
}
