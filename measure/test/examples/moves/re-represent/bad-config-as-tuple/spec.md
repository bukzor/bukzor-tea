# Page layout

Requirements any acceptable variant meets, whatever the type of a page. A page
has a width, a height and a margin, all integers.

- **R1 Area.** A page's area is its width times its height.
- **R2 Content size.** Its content width is the width less two margins, its
  content height the height less two margins; both may go negative when the
  margin is large.
- **R3 Fits.** `fits(page, width, height)` is true when the width is at most
  the content width and the height at most the content height; exactly equal
  fits, and a box that is too wide or too tall alone does not.
- **R4 Scaling.** `scaled(page, k)` is the page with width, height and margin
  each multiplied by `k`.

## Where the sides differ

- before: a page is the frozen dataclass `Page(width, height, margin)`, with
  those names as attributes.
- after: a page is a plain tuple `(width, height, margin)`; there is no
  `Page` class, only the type alias.
