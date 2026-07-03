# HTTP `QUERY` method demo

![QUERY demo image](./query-method-demo/query-method-demo.svg)

This repo shows `QUERY` support in two Python web frameworks:

- FastAPI
- Django

The code is small on purpose. It is meant as a working reference, not a full app.

## What is included

- `fastapi-app/` - FastAPI example
- `django-app/` - Django example
- `docs/` - short notes
- `tests/` - request-level tests

## Quick start

Each app has its own dependency file.

### FastAPI

```bash
cd fastapi-app
python -m pip install -r requirements.txt
uvicorn app.main:app --reload
```

Try it:

```bash
curl -X QUERY http://127.0.0.1:8000/query -H "content-type: application/json" -d "{\"q\":\"hello\"}"
```

### Django

```bash
cd django-app
python -m pip install -r requirements.txt
python manage.py runserver
```

Try it:

```bash
curl -X QUERY http://127.0.0.1:8000/query/ -H "content-type: application/json" -d "{\"q\":\"hello\"}"
```

## Notes

- FastAPI and Django both check `request.method`.
- Starlette can route custom methods directly.
- Some proxies and gateways may still block unknown verbs.
- OpenAPI support may be limited.
- RFC: [RFC 10008: The HTTP QUERY Method](https://www.rfc-editor.org/info/rfc10008/)
- RFC Editor: [rfc-editor.org](https://www.rfc-editor.org/)

## License

Add your preferred license before publishing.
