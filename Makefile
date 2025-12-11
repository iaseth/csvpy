
build: zip exe

release: build
	cp csv build/csv

install: build
	cp csv ~/.local/bin/

zip: clean
	cd csvpy && zip -r ../csvpy.zip . -x "*/__pycache__/*"

exe:
	echo '#!/usr/bin/env python3' | cat - csvpy.zip > csv && chmod +x csv
	rm csvpy.zip

deploy: build
	cp csv ~/.local/bin/

clean:
	rm -f csvpy.zip csv
	rm -rf csvpy/**/*.pyc
	rm -rf csvpy/**/__pycache__
