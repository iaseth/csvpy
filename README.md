# csppy

```
usage: csv [-h] [-o OUTPUT] [--overwrite] [--limit LIMIT]
           [--bool BOOL [BOOL ...]] [--int INT [INT ...]]
           [--float FLOAT [FLOAT ...]] [--lower LOWER [LOWER ...]]
           [--upper UPPER [UPPER ...]] [--add ADD [ADD ...]]
           [--drop DROP [DROP ...]] [--keep KEEP [KEEP ...]] [--html] [--json]
           [--markdown] [--xml] [--clean] [--pretty] [--debug]
           filepaths [filepaths ...]

positional arguments:
  filepaths             Input filenames

options:
  -h, --help            show this help message and exit
  -o OUTPUT, --output OUTPUT
                        Optional output filepath
  --overwrite, -w       Overwrite original file
  --limit LIMIT, -n LIMIT
                        Limit number of rows
  --bool BOOL [BOOL ...], -b BOOL [BOOL ...]
                        Convert columns to boolean
  --int INT [INT ...], -i INT [INT ...]
                        Convert columns to integer
  --float FLOAT [FLOAT ...], -f FLOAT [FLOAT ...]
                        Convert columns to float
  --lower LOWER [LOWER ...]
                        Convert columns to lowercase
  --upper UPPER [UPPER ...]
                        Convert columns to uppercase
  --add ADD [ADD ...], -a ADD [ADD ...]
                        Add empty columns
  --drop DROP [DROP ...], -d DROP [DROP ...]
                        Drop certain columns
  --keep KEEP [KEEP ...], -k KEEP [KEEP ...]
                        Keep certain columns
  --html                Output HTML
  --json, -j            Output JSON
  --markdown, -m        Output Markdown
  --xml, -x             Output XML
  --clean, -c           Remove empty rows
  --pretty, -p          Pretty print
  --debug, -z           Turn on debug mode
```
