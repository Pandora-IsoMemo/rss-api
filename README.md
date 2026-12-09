# RSS-API

## Dependency Management

This project uses [pipenv](https://pipenv.pypa.io/) for dependency management. To install or update dependencies:

- To install exactly what is specified in `Pipfile.lock` (reproducible environment):
	```bash
	pipenv sync
	```
- To update all packages to the latest allowed by your `Pipfile` and regenerate `Pipfile.lock`:
	```bash
	pipenv update
	```
- To update a specific package and regenerate `Pipfile.lock`:
	```bash
	pipenv update <package-name>
	```

Make sure to activate your pipenv shell or use `pipenv run` for commands if not already inside the environment.

### After editing the Pipfile

`pipenv sync` installs what is in `Pipfile.lock`. After manual changes to the `Pipfile` run:

```bash
pipenv lock          # regenerate Pipfile.lock from the Pipfile
pipenv sync --dev    # install the locked packages, including dev dependencies
pipenv run pytest    # verify nothing broke
```

Commit both `Pipfile` and `Pipfile.lock`; the Docker build uses `pipenv install --deploy`, which fails if they are out of sync.

## Running the API Locally

> [!IMPORTANT]
> Ensure you have a VPN connection to the server and opened a tunnel to the db.

Start API locally via

```
pipenv run uvicorn api.main:app --reload
```

The API returns title, text and ts_item_published for all articles within the specified time range. 

## Running the Tests

The tests use [pytest](https://docs.pytest.org/) and mock MongoDB with `mongomock`, so no database connection or VPN is needed.

Install the dev dependencies (if not already done) and run all tests via

```bash
pipenv install --dev
pipenv run pytest
```

To run a single test file or test:

```bash
pipenv run pytest tests/test_articles.py
pipenv run pytest tests/test_articles.py::test_empty_collection_returns_empty_list
```

## Versioning with bumpver

This project uses [bumpver](https://github.com/mbarkhau/bumpver) for version management, following calendar versioning (`YYYY.MM.PATCH`). Versioning is configured in `pyproject.toml`.

- To bump the patch version (e.g., `2025.11.0` → `2025.11.1`):
	```bash
	pipenv run uvicorn api.main:app --reload
	bumpver update --patch
	```
- To bump the minor version (e.g., `2025.11.1` → `2025.12.1`):
	```bash
	pipenv run bumpver update --minor
	```
- To bump the major version (e.g., `2025.12.1` → `2026.1.1`):
	```bash
	pipenv run bumpver update --major
	```
- To preview the version change without making changes, use the `--dry` flag:
	```bash
	pipenv run bumpver update --dry --patch
	```

By default, bumpver will update the version, commit, tag, and push the changes as configured in `pyproject.toml`.

