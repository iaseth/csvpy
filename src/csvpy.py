#!/usr/bin/env python3

import argparse

from pycsv import CsvTable



def get_args():
	parser = argparse.ArgumentParser()

	parser.add_argument("filepaths", nargs="+", help="Input filenames")
	parser.add_argument("-o", "--output", help="Optional output filepath", default=None)
	parser.add_argument("--overwrite", "-w", action='store_true',
		help="Overwrite original file", default=False)
	parser.add_argument("--limit", "-n", type=int, default=0, help="Limit number of rows")

	parser.add_argument("--bool", "-b", nargs="+", help="Convert columns to boolean")
	parser.add_argument("--int", "-i", nargs="+", help="Convert columns to integer")
	parser.add_argument("--float", "-f", nargs="+", help="Convert columns to float")

	parser.add_argument("--lower", "-l", nargs="+", help="Convert columns to lowercase")
	parser.add_argument("--upper", "-u", nargs="+", help="Convert columns to uppercase")

	parser.add_argument("--add", "-a", nargs="+", help="Add empty columns")
	parser.add_argument("--drop", "-d", nargs="+", help="Drop certain columns")
	parser.add_argument("--keep", "-k", nargs="+", help="Keep certain columns")

	parser.add_argument("--html", "-H", action='store_true', help="Output HTML", default=False)
	parser.add_argument("--json", "-j", action='store_true', help="Output JSON", default=False)
	parser.add_argument("--markdown", "-m", action='store_true', help="Output Markdown", default=False)
	parser.add_argument("--xml", "-x", action='store_true', help="Output XML", default=False)

	parser.add_argument("--clean", "-c", action='store_true', help="Remove empty rows", default=False)
	parser.add_argument("--pretty", "-p", action='store_true', help="Pretty print", default=False)
	parser.add_argument("--debug", "-z", action='store_true', help="Turn on debug mode", default=False)
	return parser.parse_args()


def main():
	args = get_args()
	for filepath in args.filepaths:
		csv_table = CsvTable(args, filepath)

		if args.html:
			out = csv_table.to_html()
		elif args.json:
			out = csv_table.to_json()
		elif args.markdown:
			out = csv_table.to_markdown()
		elif args.xml:
			out = csv_table.to_xml()
		else:
			out = csv_table.to_csv()

		if args.overwrite:
			out.write_to_file(filepath)
			print(f"Saved: {filepath}")
		elif args.output:
			out.append_to_file(args.output)
			print(f"Saved: {args.output}")
		else:
			out.log()


if __name__ == '__main__':
	main()
