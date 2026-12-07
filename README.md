# logbrief

A small command-line tool that summarizes log files.

## Features

- Counts log entries by level (`INFO`, `WARNING`, `ERROR`)
- Shows the most common messages
- Filters entries by level
- Reads files one line at a time, so large logs use very little memory

## Installation

```
git clone https://github.com/ursfriendlyhari/logbrief.git
cd logbrief
pip install -e .
```

Requires Python 3.10 or newer.

## Usage

Each line of the log should look like this:

```
2026-12-01 09:02:30 ERROR Failed to load config file
```

Count entries by level:

```
logbrief summary app.log
```

```
INFO: 4
ERROR: 4
WARNING: 1
```

Show the most common messages (default limit is 3):

```
logbrief top app.log --limit 1
```

```
3  Database connection lost
```

Show only the entries of one level:

```
logbrief filter app.log --level ERROR
```

If the file doesn't exist, `logbrief` prints a short error and exits with code 1.

## Project layout

```
src/logbrief/parser.py   parsing and counting
src/logbrief/cli.py      command-line interface
```

## Status

Early development. Tests and more commands are planned.