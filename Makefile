
build: zip exe

release: build
	cp csv build/csv

install: build
	cp csv ~/.local/bin/

zip: clean
	cd src && zip -r ../src.zip . -x "*/__pycache__/*"

exe:
	echo '#!/usr/bin/env python3' | cat - src.zip > csv && chmod +x csv
	rm src.zip

deploy: build
	cp csv ~/.local/bin/

clean:
	rm -f src.zip csv
	rm -rf src/**/*.pyc
	rm -rf src/**/__pycache__
