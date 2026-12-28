# S3 with Python and uv

A small Python app that creates a bucket in S3-compatible storage, then creates, lists, reads, updates and deletes files. It uses boto3, with [uv](https://docs.astral.sh/uv/) managing Python and the packages.

## Run it

You need uv and Docker.

```bash
docker compose up -d --wait   # starts local storage
uv run app.py
```

To run the app in Docker as well:

```bash
docker compose run --build --rm app
```

To use other storage, set `S3_ENDPOINT_URL`, `AWS_ACCESS_KEY_ID` and `AWS_SECRET_ACCESS_KEY`. If port 9000 is already taken, change the first number in `compose.yaml` and set `S3_ENDPOINT_URL` to match.

The passwords here are for local use only.
