---
label: EFFECT_TEA_NO_CANCEL
standing: bare
verify: >-
  mkdir -p trash/prior-art && cd trash/prior-art &&
  curl -sfL https://raw.githubusercontent.com/fgaudo/effect-tea/df46d6a4134b24ff452c9c9b112654a676a9c729/site/guide/commands.md -o effect-tea-commands.md &&
  grep -q '^\*\*Commands cannot be cancelled\.\*\* Once started, a command runs to its end, and its message arrives, even if the state' effect-tea-commands.md
---

# effect-tea's commands cannot be cancelled: every reply arrives, and `update` decides whether it still applies

The effect-tea library (`@fgaudo/effect-tea`, read at commit `df46d6a`)
documents that once a command starts it runs to its end and its message
arrives, "even if the state has moved on". Only the end of the whole run
stops commands. Work that should stop must be a subscription.

This is the opposite of the spec's F9, where a handler may return a cancel
function and `stop` calls it. Its stated reason is that cancelling a
command would cut an operation such as a save in half, and that not
cancelling keeps commands plain data.

The consequence it accepts: `update` must decide, when a reply arrives,
whether the reply still applies. Its keyed children carry an instance
number for that purpose ([instance numbers][inst]).

What was read is the library's own guide and, for the declared-routing
spike, its source; none of it was installed or run.

Evidence: [failure and late replies][dr].

[inst]: effect-tea-instance-numbers.md
[dr]: ../../../../spikes/declared-routing/README.md#how-effect-tea-works
