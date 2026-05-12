# CloudDesk

CloudDesk is a Python-based cloud account management application. It lets you manage multiple cloud provider accounts (AWS, GCP, Azure, etc.) from a simple command-line interface.

## Getting Started

### Prerequisites
- Python 3.10+

### Installation

```bash
git clone https://github.com/olopadekehinde98-spec/Taskly.git
cd Taskly
pip install -r requirements.txt
```

### Running the App

```bash
python main.py
```

## Features

- Add cloud accounts by name and provider
- List all registered accounts
- Remove accounts

## Project Structure

```
clouddesk/
├── __init__.py     # Package metadata
├── app.py          # Main application and menu
└── account.py      # Account and AccountManager classes
main.py             # Entry point
requirements.txt    # Dependencies
```
