# Notes on `QUERY`

`QUERY` is defined in RFC 10008.

Official sources:

- [RFC 10008: The HTTP QUERY Method](https://www.rfc-editor.org/info/rfc10008/)
- [RFC Editor](https://www.rfc-editor.org/)

Why it exists:

- it lets you send query input in the request body
- it keeps the request safe and idempotent
- it avoids stuffing complex filters into the URL

What to watch for:

- reverse proxies may reject unknown verbs
- API gateways and WAFs may strip or normalize them
- generated clients may not support them
- browser tooling may behave inconsistently

`QUERY` is safe and idempotent. The RFC positions it as a way to handle more complex reads without overloading `GET` or falling back to `POST`.

If you need broad compatibility, `POST /search` is still the safer choice.
