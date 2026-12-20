# Threat model — opened early, deliberately unfinished

This document exists before the code does. The archivar is the one piece of
Trapez whose failure modes are legal and social as much as technical, and
those questions are cheaper to answer now than to retrofit.

**Status: questions, not answers.** It is filled in before implementation
starts (Trapez M5), and nothing is built from it until it is.

## What it is supposed to protect

1. **The integrity of the record.** An archived conversation must be what was
   actually said, in the order it was said, with nothing removed.
2. **The visibility of the recording.** Nobody in a recorded room may be
   unaware that it is recorded.
3. **Everything that is not recorded.** A room without an archivar must stay
   unreadable to the operator — the archivar must not become a way to reach
   into rooms it was never invited to.

## Who it is protecting against

| | |
|---|---|
| An administrator who wants to read a room they are not in | The archivar holds no keys but its own, and receives sessions only for rooms it is a member of |
| Someone who wants a record changed after the fact | Append-only storage, and the Matrix event graph's own hash chain as a cross-check |
| Someone who wants to record without telling anybody | It is a visible room member. Hiding it would mean changing the client, which is a change anyone can read |
| An attacker who takes the archivar's host | Open: what they get, how fast it is noticed, and what the archive's own integrity guarantees are worth afterwards |

## Open questions

- **Archive format.** WORM on a filesystem, S3 with Object Lock, or handing
  off to an existing archive system. Each has different answers for retention,
  deletion requests under the GDPR, and proving nothing was altered.
- **Retention and erasure.** An immutable archive and a right to erasure pull
  in opposite directions. The answer is probably crypto-shredding per subject,
  and it needs to be designed in, not bolted on.
- **Credentials.** Where the archivar's own access token and device keys live,
  who can read them, and how they are rotated.
- **What happens when it falls behind**, or is offline while a room is active.
  A gap in an audit trail has to be visible as a gap, never as silence.
- **Verification.** Who verifies the archivar's device, and how a room member
  can check that the thing in the member list is the archivar the operator
  says it is.
