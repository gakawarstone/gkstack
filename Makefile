.PHONY: install update

install:
	python3 scripts/install.py

update:
	git pull --ff-only
	$(MAKE) install
