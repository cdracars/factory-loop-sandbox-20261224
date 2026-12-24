# Integer identity and visible checks

The `value(n)` function returns `n` unchanged. For an integer input, the
result is the same integer: negative values, zero, and positive values are
preserved. The function performs no conversion, arithmetic, or validation.

The adapter reads one JSON value from standard input, passes the decoded
value to the function, and writes the result as JSON to standard output.

The visible checks assert that the result equals the input for each of
`-1`, `0`, `1`, and `2`. They also check every integer from `-20` through
`20`, inclusive. If all assertions pass, they print
`visible checks and public property passed`.

These checks demonstrate integer identity over the tested range. They do
not exhaustively test all integers, test other input types, or exercise the
JSON adapter.
