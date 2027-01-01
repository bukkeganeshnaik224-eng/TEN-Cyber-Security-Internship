# Design Notes

## Scope
This training project models core library operations and provides operational security documentation. It is not a complete production library portal.

## Design decisions
- `Book` is immutable; state changes replace the stored record rather than mutating it in place.
- `Library` owns book records and exposes add, get, borrow, return, and list operations.
- Validation is performed at the domain boundary.
- Errors are explicit (`ValueError` for invalid state/input; `KeyError` for missing records).
- Unit tests cover normal operations and negative/edge cases.
- No secrets, real user data, or private keys are stored in this repository.

## Production next steps
- Replace in-memory storage with a database and parameterised queries.
- Add authentication, role-based authorisation, CSRF protection for browser forms, secure session handling, and audit logging.
- Add rate limiting, structured logs, backups, monitoring, and dependency scanning.
- Store secrets in a managed secret store; never commit `.env` files.
- Add integration tests against an isolated test database.
