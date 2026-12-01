# OpenAPI Samples

Turn an OpenAPI document into copyable request starters.

<p align="center"><img src="assets/banner.svg" alt="OpenAPI Samples animated banner" width="100%"></p>

![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB) ![Runtime](https://img.shields.io/badge/Runtime-stdlib-16A34A) ![License](https://img.shields.io/badge/License-MIT-8B5CF6)

## Why it exists

A specification describes endpoints, but developers still assemble the first request by hand. This tool generates cURL starters from local OpenAPI 3 JSON documents.

## Features

- Lists operations by method, path and operationId.
- Builds cURL commands with path, query and header parameters.
- Uses explicit JSON examples or simple schema-derived sample values.
- Never sends a request or requires an API key.

## Run

```bash
python3 main.py openapi.json
python3 main.py openapi.json --operation createUser
python3 main.py openapi.json --json
python3 -m unittest discover -s tests -v
```

## Limitations

The first version reads JSON, not YAML. It does not resolve $ref values, model authentication flows or guarantee that a generated body satisfies every schema constraint. Treat output as a starter to review.

## License

MIT. See [LICENSE](LICENSE).

More tools: [error404dt.ir](https://error404dt.ir).
