# Integer identity

The function `value(n)` returns its argument unchanged. For every integer `n`,
its result equals `n`: negative values stay negative, zero stays zero, and
positive values retain their value. The function performs no arithmetic,
conversion, or type validation.

The adapter reads a JSON value from standard input, passes the decoded value
to `value`, and writes the result as JSON to standard output.

## Visible checks

The visible checks assert that `value(n) == n` for the explicit examples
`-1`, `0`, `1`, and `2`. They also check every integer from `-20` through `20`,
inclusive, using the same equality assertion. If all assertions pass, they
print `visible checks and public property passed`.

These checks exercise a finite integer range. The implementation itself
returns the input directly, so the identity behavior also applies to integers
outside that range.
