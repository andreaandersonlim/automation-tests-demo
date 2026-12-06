### How to run the test

Copy the test env template onto `.env` file
``` sh
cp test.env .env
```

Update `HOST` env var in .env file as per your environment host

```sh
uv run pytest
```

### Override env file on runtime

```sh
uv run --env-file {env_file} pytest
```