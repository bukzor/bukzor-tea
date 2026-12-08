/**
 * What a program may cause on the web, as Elm's `Http.get` with
 * `expectString`: that the text at a URL be got; and what follows, `Got` or
 * `GetFailed`. The host modules that perform it are a host's.
 */

/** A URL. A name, not a type: TypeScript has no `NewType` but by a cast. */
export type Url = string;

/** That the text at `url` be got. What follows is a `Got` or a `GetFailed`. */
export class Get {
  readonly url: Url;

  constructor(url: Url) {
    this.url = url;
  }
}

/** The text at `url` was got: `text`. */
export class Got {
  readonly url: Url;
  readonly text: string;

  constructor(url: Url, text: string) {
    this.url = url;
    this.text = text;
  }
}

/** The text at `url` could not be got. */
export class GetFailed {
  readonly url: Url;

  constructor(url: Url) {
    this.url = url;
  }
}
