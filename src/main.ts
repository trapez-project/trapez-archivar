/**
 * The archivar, when there is one.
 *
 * Today this does one thing: it proves the boundary is real. It imports
 * `@trapez-project/matrix-core` in Node, with no browser anywhere, and uses
 * it. If that ever stops working, the library has grown a dependency on a
 * screen and the whole three-repository arrangement has quietly failed.
 *
 * It deliberately does not pretend to archive anything. See README.md.
 */
import { normalizeUserId } from '@trapez-project/matrix-core'

export function placeholder(): string {
  const who = normalizeUserId('archivar', 'example.org')
  return `Not implemented. The shared library works, though: ${who}`
}

console.log(placeholder())
