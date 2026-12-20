# trapez-archivar

A logging member for [Trapez](https://github.com/trapez-project/trapez-chat-client)
rooms. It will join a room like anybody else, visible in the member list, and —
verified like any other device, and so receiving the same keys — it will be
able to read what is said and write it into an archive that cannot be altered
afterwards.

> **There is nothing here yet.** This repository is a scaffold: a build, a
> lint boundary, CI and this document. Implementation follows Trapez **M5**,
> with a threat model of its own written before the first line of archiving
> code. See [the roadmap](https://github.com/trapez-project/trapez-chat-client/blob/main/ROADMAP.md).
>
> Nothing in Trapez archives message content today.

## Why it is a separate program

Because it has to be, in two senses.

**Technically:** the client runs in a browser, on the machine of whoever is
chatting. A component that keeps an audit archive must not. It runs on a
server the operator trusts, with its own credentials, its own storage and its
own access rules.

**Honestly:** an archive that lives inside the chat client is indistinguishable
from a back door. This one is a room member. It appears in the member list.
Everyone in the room can see that it is there, and can see it leave. That
visibility is the difference between a recording people know about and
surveillance — legally in Germany, under the Betriebsverfassungsgesetz and the
GDPR, and practically, in whether anyone trusts the product.

## What it will not be

Trapez has a standing rule, and this repository is where it would be easiest
to break:

> **No key escrow. No master key. No back door.** Not for operators, not for
> administrators, not on a customer's request, not "just for debugging".

The archivar does not get a copy of anybody's keys. It gets its **own device**,
verified in the open, which receives Megolm sessions the same way every other
device in the room does — because it is in the room. Take it out of the room
and it sees nothing from then on. That is the whole design, and anything that
weakens it is not a feature request, it is a different product.

## How it will work

| | |
|---|---|
| Identity | Its own Matrix account and device, cross-signed and verified |
| Joining | Invited to a room like a person, visible in the member list |
| Reading | Decrypts with the Megolm sessions it receives as a member |
| Writing | An append-only archive — the format is still open: WORM on a filesystem, S3 with Object Lock, or an archive system it hands off to |
| Shared code | [`@trapez-project/matrix-core`](https://github.com/trapez-project/trapez-matrix-core), the same library the client uses, so an archived message is the message the client showed |

The last row is the reason this repository exists already rather than in six
months: it keeps the library honest. `src/main.ts` imports the library and
uses it in plain Node, and CI runs that. The day the library grows a
dependency on a browser, this repository goes red.

## What this repository checks

A sensible share of the work, not all of it:

- **Here:** types, lint, documentation, and that the shared library imports and
  runs in Node. No tests, because there is no behaviour yet.
- **[trapez-matrix-core](https://github.com/trapez-project/trapez-matrix-core):**
  unit tests for the shared logic.
- **[trapez-chat-client](https://github.com/trapez-project/trapez-chat-client):**
  components, the browser suite, accessibility, the production build.

## Running the placeholder

No npm on the host — containers only, as everywhere in Trapez:

```bash
docker run --rm -v "$PWD":/app -w /app node:22-alpine sh -c "npm install && npm start"
```

## Licence

Apache 2.0, the same as the rest of Trapez. See [LICENSE](LICENSE).
