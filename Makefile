FLAME_REV := 1a4f0656f9f3759c3ede49cbb3b6e82d6f810f2d
FLAME := vendor/flame
.PHONY: baseline test flow-test
baseline:
	mkdir -p vendor
	test -d $(FLAME)/.git || git clone https://github.com/marcoarment/flame.git $(FLAME)
	git -C $(FLAME) checkout --detach $(FLAME_REV)
	cd $(FLAME)/lame && sh configure --disable-shared --enable-static && $(MAKE)
test: baseline
	python3 tests/conformance.py $(FLAME)/lame/frontend/lame
flow-test:
	for source in src/*.flow; do flow run $source || exit 1; done
