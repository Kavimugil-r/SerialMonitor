# SerialMonitor — Professional Edition

**A PyQt5 desktop serial-port monitor for engineers who need a stable, themeable, single-instance GUI to talk to microcontrollers, sensors, and other embedded hardware.**

[![Python](https://img.shields.io/badge/Python-3.7%2B-3776AB?logo=python&logoColor=white)](https://www.python.org/)
[![PyQt5](https://img.shields.io/badge/PyQt5-5.15%2B-41CD52?logo=qt&logoColor=white)](https://www.riverbankcomputing.com/software/pyqt/)
[![pyserial](https://img.shields.io/badge/pyserial-3.5%2B-008B8B)](https://pyserial.readthedocs.io/)
[![psutil](https://img.shields.io/badge/psutil-5.8%2B-FCD7C1)](https://psutil.readthedocs.io/)
[![PyInstaller](https://img.shields.io/badge/PyInstaller-4%2B-000000)](https://pyinstaller.org/)
[![License](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

---

## Project Overview

SerialMonitor is a Windows-friendly GUI utility for engineers who live in front of a serial terminal. It wraps `pyserial` in a tabbed PyQt5 application with four visual themes, hex/text/binary transmission modes, configurable buffer sizes, automatic logging, and a single-instance lock so the application does not duplicate itself when launched twice. The codebase is split into a clean core (serial handler), UI layer (theme + widgets), and utility layer (data processing, error handling), making it easy to extend with new features or repackage as a portable executable.

## Why It Exists

Engineers who debug embedded hardware outgrow Arduino-style serial monitors quickly: they want timestamps, hex views, repeatable themes, automatic logs, and the ability to drop a single `.exe` on a field laptop. SerialMonitor Professional Edition packages all of that into one self-contained GUI utility without depending on a heavy IDE or a fragile command-line tool.

## Key Features

- Tabbed PyQt5 GUI with separate panels for connection control, live data, transmission, statistics, and logs.
- Four built-in themes: Light Green (default), Purple, Green & Yellow, and Dark, switchable from the View menu without restarting.
- Live data display with timestamp toggles and configurable display buffer sizes.
- Data transmission in three formats — Text, Hex, and Binary — with selectable line endings.
- Connection management with port enumeration, baud-rate selection, and advanced settings.
- Real-time statistics display covering connection state and data throughput.
- Automatic data logging with optional export for offline analysis.
- Single-instance enforcement so the application opens only once per workstation.
- Non-blocking I/O driven by `threading` and `queue`, keeping the UI responsive under heavy traffic.
- Robust error handling through a dedicated `error_handler` utility module.
- Resource monitoring hooks via `psutil` for diagnostics.
- PyInstaller-driven packaging into a portable folder or single executable.

## Architecture Overview

SerialMonitor follows a layered architecture with a strict separation between the serial transport, the presentation layer, and the utility helpers. The entry point (`main.py`) validates the runtime, then delegates to `src/gui_application.py`, which composes the Qt application, mounts the UI layer, and hands the serial port off to the core handler running on its own thread.

- Entry (`main.py`) checks Python >= 3.7, PyQt5 availability, and pyserial availability before bootstrapping the GUI.
- Core (`src/core/serial_handler.py`) owns the `Serial` instance and emits data over a `queue.Queue` that the UI consumes via a Qt timer.
- UI Layer (`src/ui/`) renders the tabbed shell, the theme system, and every form/table widget; theme switching swaps a global stylesheet at runtime.
- Utilities (`src/utils/data_processor.py`, `src/utils/error_handler.py`) handle parsing (Text/Hex/Binary) and centralised exception logging.
- Configuration (`src/config/settings.py`) holds defaults for buffer size, baud rate, theme, and log paths.
- Packaging (`build_executable.py`, `advanced_builder.py`) wraps the project via PyInstaller into a `dist/SerialMonitor` folder with `_internal` dependencies.

## Tech Stack

| Layer | Technology | Version |
| --- | --- | --- |
| Language | Python | 3.7+ |
| GUI Framework | PyQt5 | 5.15+ |
| Serial I/O | pyserial | 3.5+ |
| System Monitoring | psutil | 5.8+ |
| Concurrency | threading, queue | stdlib |
| Logging | logging | stdlib |
| Packaging | PyInstaller | 4.0+ (up to 6.0) |
| Linting (dev) | flake8 | 4.0+ |
| Testing (dev) | pytest | 6.0+ |
| Docs (dev) | markdown | 3.3+ |

## Folder Structure

```text
SerialMonitor/
├── main.py                          # Entry point: environment validation + GUI bootstrap
├── build_executable.py              # PyInstaller build driver
├── advanced_builder.py              # Extended build options
├── verify_build.py                  # Post-build smoke test
├── final_verification.py            # End-to-end verification harness
├── debug_app.py                     # Debug launcher
├── test_built_app.py                # Test the packaged executable
├── convert_to_pdf.py                # Documentation conversion helper
├── requirements.txt                 # Pinned dependency ranges
├── LICENSE.txt                      # MIT license
├── SerialMonitor.ico                # Application icon
├── src/
│   ├── gui_application.py           # Qt application bootstrap, main window
│   ├── config/
│   │   └── settings.py              # Default config (buffer, baud, theme)
│   ├── core/
│   │   └── serial_handler.py        # Serial transport + queue producer
│   ├── ui/
│   │   ├── vscode_theme.py          # Active theme system
│   │   └── vscode_theme_backup.py   # Backup/legacy theme variants
│   └── utils/
│       ├── data_processor.py        # Text/Hex/Binary parsing
│       └── error_handler.py         # Centralised exception logging
├── FUNCTIONAL_ANALYSIS.md            # Feature-by-feature analysis
├── TECHNICAL_DOCUMENTATION.md       # Implementation details
├── SERIAL_MONITOR_USER_GUIDE.md     # Operator guide
├── PROJECT_COMPLETION_SUMMARY.md    # Release summary
└── CLEANUP_SUMMARY.md               # Cleanup notes
```

## Installation and Setup

### Prerequisites

- Python 3.7 or higher
- Windows 7+ (also runs on macOS/Linux with PyQt5)
- A free COM port or USB-serial adapter for hardware use

### For End Users (Pre-built)

1. Download the latest release archive from the GitHub Releases page.
2. Extract the `SerialMonitor/` folder to your preferred location.
3. Double-click `SerialMonitor.exe`. No installer is required.

### For Developers

```bash
git clone https://github.com/KavimugilRajasekar/SerialMonitor.git
cd SerialMonitor

# (Recommended) create a virtual environment
python -m venv .venv
.venv\Scripts\activate    # Windows
# source .venv/bin/activate  # macOS / Linux

# Install dependencies
pip install -r requirements.txt

# Run the GUI
python main.py
```

`main.py` will refuse to start if PyQt5 or pyserial is missing; install them with `pip install PyQt5 pyserial psutil`.

## Usage and Examples

### Connecting to a Device

1. Launch the application and open the **Connection** tab.
2. Select the COM port from the dropdown (the list is populated from `serial.tools.list_ports`).
3. Choose a baud rate and any advanced settings, then click **Connect**.
4. The status indicator turns green and the live data tab starts receiving bytes.

### Sending Data

1. Type your payload into the send field at the bottom of the control panel.
2. Select the encoding: **Text**, **Hex**, or **Binary**.
3. Pick a line-ending suffix (LF, CR, CRLF, or none).
4. Click **Send** or press Enter.

### Switching Themes

1. Open **View → Theme**.
2. Pick one of *Light Green*, *Purple*, *Green & Yellow*, or *Dark*.
3. The stylesheet swaps immediately; no restart required.

### Logging a Session

1. Toggle **Logging** in the stats tab.
2. Choose an output file path; data is appended with timestamps if enabled.
3. Stop logging at any time; the file remains valid for offline analysis.

### Building a Distributable

```bash
# Default build
python build_executable.py

# Advanced build options
python advanced_builder.py
```

The output lives in `dist/SerialMonitor/` containing `SerialMonitor.exe` plus the `_internal/` dependency tree. Copy the entire folder to the target machine.

## Configuration

- **Buffer sizes**: configured in `src/config/settings.py`; both the live display buffer and the receive queue are tunable.
- **Theme**: chosen from the View menu at runtime; the default is Light Green.
- **Baud rate**: classic rates (9600, 19200, 38400, 57600, 115200, etc.) are supported by `pyserial`; custom rates are passed through.
- **Data format**: Text, Hex, and Binary are mutually exclusive per send operation.
- **Logging**: file path and timestamp prefix are configurable per session.
- **Single-instance**: enforced via a process-level lock; a second launch surfaces a friendly "already running" notification instead of a duplicate window.
- **PyInstaller**: the build script defaults to one-folder mode with `windowed=True` for Windows.

## Learning Outcomes

- Building a responsive PyQt5 application that streams live serial data without freezing the UI.
- Separating a Qt GUI project into transport, presentation, utility, and configuration layers.
- Implementing theme switching via runtime stylesheet swaps without restart.
- Using `threading` + `queue` to bridge a blocking `Serial.read()` call to a Qt event loop.
- Enforcing single-instance behaviour with a process lock.
- Packaging a Python desktop app with PyInstaller for distribution to non-developers.
- Writing a defensive `main.py` that validates the runtime environment before launching.

## Challenges Faced

- Keeping the UI responsive while a serial port streams at high baud rates required careful decoupling between the read thread and the Qt event loop.
- Theme switching had to swap a stylesheet atomically without losing user-applied widget state.
- PyInstaller bundling of PyQt5 plugins (`platforms/qwindows.dll`, etc.) needed explicit `--add-data` flags during the initial build.
- Single-instance enforcement across platforms needed a portable lock strategy.
- Text, Hex, and Binary encodings had to share a single send pipeline while preserving the original payload for logging.

## Future Improvements

- Cross-platform installers (`.dmg` for macOS, `.AppImage` for Linux).
- A plotting panel for streaming numeric values from the serial stream.
- Per-port macros and scripted sequences for repeatable hardware tests.
- Plugin system for protocol decoders (Modbus, SCPI, etc.).
- Auto-reconnect with exponential back-off and persistent connection profiles.

## Contribution Guidelines

1. Fork the repository and create a feature branch: `git checkout -b feat/<topic>`.
2. Keep new logic inside the appropriate layer (`core/`, `ui/`, `utils/`, `config/`); do not pile everything into `gui_application.py`.
3. Add or update `pytest` coverage for parsing utilities, and run `flake8` before pushing.
4. If you change the Qt widget tree, take a screenshot and attach it to the PR.
5. Discuss large UI overhauls or new packaging targets in an issue first.

## License

This project is distributed under the MIT License. See [`LICENSE.txt`](LICENSE.txt) for the full text.

## Author

**Kavimugil Rajasekar**

- Portfolio: [KavimugilRajasekar.github.io](https://KavimugilRajasekar.github.io)
- GitHub: [github.com/KavimugilRajasekar](https://github.com/KavimugilRajasekar)