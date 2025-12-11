#!/usr/bin/env python3

import argparse

from pycsv import CsvFile



def get_args():
	parser = argparse.ArgumentParser()

	parser.add_argument("filepaths", nargs="+", help="Input filenames")
	parser.add_argument("-c", "--container", nargs="+", metavar="SELECTOR", help="CSS selectors for listings container")
	parser.add_argument("--limit", "-n", type=int, default=0, help="Limit number of rows")

	parser.add_argument("-o", "--output", help="Optional output filepath", default=None)
	parser.add_argument("--debug", "-z", action='store_true', help="Turn on debug mode", default=False)
	return parser.parse_args()


def main():
	args = get_args()
	for filepath in args.filepaths:
		csv_file = CsvFile(filepath, args)
		csv_file.log()


if __name__ == '__main__':
	main()
