# ERP Timetable Parser

A Python script to parse BITS Pilani ERP timetable HTML into a structured JSON format.

## Description

This tool extracts course information from BITS Pilani ERP's timetable page and converts it into a JSON format. Each course entry contains:

- Course code (e.g., "EEE F241")
- Course name (e.g., "MICROPROC & INTERFACING")
- Components with their sections (Lecture, Tutorial, Laboratory)

## Setup

1. Install the required dependencies:

```bash
pip install -r requirements.txt
```

2. Save your ERP timetable page as HTML:
   - Save the page as "schedule.html"

## Usage

Run the parser:

```bash
python timetable_parser.py
```

The script will generate a `schedule.json` file with the following structure:

```json
{
  "code": "EEE F241",
  "name": "MICROPROC & INTERFACING",
  "components": {
    "Laboratory": "P13",
    "Tutorial": "T7",
    "Lecture": "L2"
  }
}
```
