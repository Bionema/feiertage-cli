# Feiertage CLI 🇩🇪

A simple Python command-line application to generate `.ics` calendar files containing German public holidays for one or multiple federal states (*Bundesländer*).

The application retrieves public holiday data from the [Feiertage API](https://feiertage-api.de/) and converts it into an iCalendar (`.ics`) file that can be imported into calendar applications such as Microsoft Outlook, Google Calendar or Apple Calendar.

## Features

- Generate `.ics` calendar files for German public holidays.
- Support for all 16 German federal states and nationwide holidays.
- Select multiple federal states in a single command.
- Specify the year for which holidays should be generated.
- Define a custom output filename.
- Avoid duplicate holiday entries when combining multiple states.
- Simple command-line interface (CLI).

## Requirements

- Python 3.10 or higher
- Internet connection (to retrieve holiday data from the API)

### Dependencies

- [requests](https://pypi.org/project/requests/) – HTTP requests to retrieve holiday data.
- [ics](https://pypi.org/project/ics/) – Creation and serialization of iCalendar files.

## Installation

Clone the repository:

```bash
git clone https://github.com/YOUR-USERNAME/feiertage-cli.git
cd feiertage-cli
```

Create and activate a virtual environment:

**Windows (PowerShell):**

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

**Linux / macOS:**

```bash
python -m venv .venv
source .venv/bin/activate
```

Install the application:

```bash
python -m pip install -e .
```

## Usage

After installation, the application can be executed directly from the terminal using the `feiertage` command.

### Basic usage

Generate a calendar using the default federal states (North Rhine-Westphalia and Baden-Württemberg):

```bash
feiertage
```

### Specify a year

```bash
feiertage --year 2026
```

### Select federal states

You can specify one or multiple federal states:

```bash
feiertage -y 2026 -b BW
```

```bash
feiertage -y 2026 -b BW NW BY
```

### Specify an output filename

```bash
feiertage -y 2026 -b BW NW -o holidays.ics
```

### Display help

```bash
feiertage --help
```

## Supported Federal States

| Abbreviation | Federal State |
|---|---|
| BW | Baden-Württemberg |
| BY | Bavaria |
| BE | Berlin |
| BB | Brandenburg |
| HB | Bremen |
| HH | Hamburg |
| HE | Hesse |
| MV | Mecklenburg-Western Pomerania |
| NI | Lower Saxony |
| NW | North Rhine-Westphalia |
| RP | Rhineland-Palatinate |
| SL | Saarland |
| SN | Saxony |
| ST | Saxony-Anhalt |
| SH | Schleswig-Holstein |
| TH | Thuringia |
| NATIONAL | Nationwide public holidays |

## Output

The generated `.ics` file contains all public holidays for the selected year and federal states.

Example:

```text
Feiertage_2026.ics
```

The file can be imported into most calendar applications that support the iCalendar format.

## API

This project uses the [Feiertage API](https://feiertage-api.de/) to retrieve German public holiday information.

The API provides holiday dates based on the selected year and federal state.

## Project Structure

```text
feiertage-cli/
│
├── pyproject.toml
├── README.md
│
└── src/
    └── feiertage_cli/
        ├── __init__.py
        └── cli.py
```

## License

This project is open source. Feel free to use, modify and improve it.

A license file can be added to specify the exact terms of use.

---

**Developed with Python.**
