PKG = kord
PYTHON_VERSION = 3.14.10
RUNTIME_ENV = kord
PYPI_ENV = pypi

RUNTIME_PYTHON = PYENV_VERSION="$(RUNTIME_ENV)" pyenv exec python
PYPI_PYTHON = PYENV_VERSION="$(PYPI_ENV)" pyenv exec python
VERSION = $(shell sed -n 's/^[[:space:]]*version="\([^"]*\)".*/\1/p' setup.py)
WHEEL = dist/$(PKG)-$(VERSION)-py3-none-any.whl
SDIST = dist/$(PKG)-$(VERSION).tar.gz

DISTR_DIRS = dist build $(PKG).egg-info
CLEAN_DIRS = kord/__pycache__ \
		kord/keys/__pycache__ \
		kord/notes/__pycache__ \
		kord/notes/constants/__pycache__ \
		kord/parsers/__pycache__ \
		app/__pycache__

.PHONY: default help pyenv update update-runtime update-pypi build install clean publish test dev

default: build

help:
	@echo "Runtime ($(RUNTIME_ENV))"
	@echo "  make update-runtime  Create the environment if missing and sync requirements.txt"
	@echo "  make install         Build the wheel and install it into $(RUNTIME_ENV)"
	@echo "  make test            Run the test suite"
	@echo "  make dev             Run dev.py"
	@echo "Packaging ($(PYPI_ENV))"
	@echo "  make update-pypi     Create the environment if missing and upgrade packaging tools"
	@echo "  make build           Build the source distribution and wheel (default)"
	@echo "  make publish         Build and upload the current version to PyPI"
	@echo "  make clean           Remove build outputs and Python caches"

# Keep existing runtime setup commands working.
pyenv update: update-runtime

define ensure_env
	@if ! pyenv prefix "$(1)" >/dev/null 2>&1; then \
		pyenv install --skip-existing "$(PYTHON_VERSION)" && \
		pyenv virtualenv "$(PYTHON_VERSION)" "$(1)"; \
	fi
endef

update-runtime:
	$(call ensure_env,$(RUNTIME_ENV))
	$(RUNTIME_PYTHON) -m pip install -r requirements.txt

update-pypi:
	$(call ensure_env,$(PYPI_ENV))
	$(PYPI_PYTHON) -m pip install --upgrade setuptools wheel twine

test:
	$(RUNTIME_PYTHON) test.py

dev:
	$(RUNTIME_PYTHON) dev.py

build:
	$(PYPI_PYTHON) setup.py sdist bdist_wheel

install: build
	$(RUNTIME_PYTHON) -m pip install --force-reinstall "$(WHEEL)"

publish: build
	$(PYPI_PYTHON) -m twine upload "$(SDIST)" "$(WHEEL)"

clean:
	-@for dir in ${DISTR_DIRS} ${CLEAN_DIRS} ; do \
		[ -d "$$dir" ] && rm -rf "$$dir" && echo "Deleted dir: $$dir" ; \
	done
