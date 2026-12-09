PKG = kord
PYENV = pypi
PYTHON_VERSION = 3.14.10

DISTR_DIRS = dist \
		build \
		${PKG}.egg-info

CLEAN_DIRS = kord/__pycache__ \
		kord/keys/__pycache__ \
		kord/notes/__pycache__ \
		kord/notes/constants/__pycache__ \
		kord/parsers/__pycache__ \
		app/__pycache__

default: build install clean

pyenv:
	pyenv install "${PYTHON_VERSION}" --skip-existing
	pyenv virtualenv "${PYTHON_VERSION}" "${PKG}"  --force
	$(MAKE) update

update:
	PYENV_VERSION="$(PKG)" pyenv exec python -m pip install -r requirements.txt

get_version: setup.py
	@$(eval VERSION := $(shell cat setup.py | grep version | cut -d'=' -f 2 | cut -d',' -f 1))

build: get_version setup.py ${PKG}
	@echo "Building ${PKG} ${VERSION}..."
	@PYENV_VERSION="$(PYENV)" pyenv exec python setup.py sdist bdist_wheel

install: get_version ${DISTR_DIRS}
	@echo "Installing ${PKG} ${VERSION}"
	@PYENV_VERSION="$(PYENV)" pyenv exec python -m pip install --ignore-installed "dist/$(PKG)-$(VERSION)-py3-none-any.whl"

clean:
	-@for dir in ${DISTR_DIRS} ${CLEAN_DIRS} ; do \
		[ -d "$${dir}" ] && rm -rf "$${dir}" && echo "Deleted dir:  $${dir}" ; \
	done

publish: dist
	@echo "Uploading to PyPI "
	@twine upload dist/*

test:
	@PYENV_VERSION=$(PKG) pyenv exec python test.py

dev:
	@PYENV_VERSION=$(PKG) pyenv exec python dev.py


