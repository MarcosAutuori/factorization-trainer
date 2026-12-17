# Factorization Trainer

An interactive educational game developed by Marcos Autuori
to help students practice integer factorization and multiplication.

## 1. Clone the repository

Open a terminal and execute:

```bash
git clone https://github.com/MarcosAutuori/factorization-trainer.git
cd factorization-trainer
```

The project provides three independent implementations:

| Version | Interface | Dependencies |
|---|---|---|
| HTML | Web browser | None |
| Pygame | Desktop application | Pygame-CE |
| Gradio | Web browser with Python server | Gradio and NumPy |

Choose one of the following options.

## 2. HTML Version

### No dependencies required

This is the simplest way to play the game.
No Python installation or additional libraries are required.

On Ubuntu/Linux, execute:

```bash
xdg-open index.html
```

Alternatively, open the `index.html` file directly in your
preferred web browser.

The game also works offline.

Keep the `pygame_sounds` directory alongside `index.html`
to enable sound effects.

## 3. Pygame Version

### System requirements

- Python 3.14 recommended
- Pygame Community Edition (Pygame-CE)
- Graphical desktop environment

### Install virtual environment support

On Ubuntu/Linux:

```bash
sudo apt install python3-venv
```

### Create a virtual environment

```bash
python3 -m venv .venv
```

### Activate the virtual environment

```bash
source .venv/bin/activate
```

### Update pip

```bash
python -m pip install --upgrade pip
```

### Install dependencies

```bash
python -m pip install -r requirements.txt
```

### Run the game

```bash
python factorization_game.py
```

Sound files are automatically generated if they are missing.

### Running the game again

There is no need to reinstall the dependencies.

```bash
cd ~/factorization-trainer
source .venv/bin/activate
python factorization_game.py
```

### Deactivate the virtual environment

```bash
deactivate
```

## 4. Gradio Version

This implementation runs a local Python server and provides
an interactive interface through a web browser.

### Create and activate a virtual environment

If you have not already created one:

```bash
python3 -m venv .venv
```

Activate it:

```bash
source .venv/bin/activate
```

### Install dependencies

```bash
python -m pip install -r requirements-gradio.txt
```

### Run the application

```bash
python factorization_gradio.py
```

Open the local URL displayed in the terminal.

The Gradio version provides a separate divisor-selection
exercise with a 150-second timer.

## 5. Compatibility

The Python implementations have been updated and tested
with Python 3.14.11.

The project uses:

- Pygame-CE 2.5.8 or later, within the 2.5 series
- Gradio 6
- NumPy 2
- Python standard library
- HTML, CSS and JavaScript

The legacy simpleaudio dependency is no longer required.

## 6. Automated Tests

Install both sets of Python dependencies:

```bash
source .venv/bin/activate
python -m pip install -r requirements.txt -r requirements-gradio.txt
```

Run the automated tests:

```bash
python -m unittest discover -s tests -v
```

The tests cover:

- Correct and incorrect answers
- Game reset
- Score calculation
- Timer expiration
- Audio generation
- Gradio interface initialization

## 7. Project Structure

```text
factorization-trainer/
├── README.md
├── index.html
├── factorization_game.py
├── factorization_gradio.py
├── requirements.txt
├── requirements-gradio.txt
├── pygame_sounds/
│   ├── button.wav
│   ├── click.wav
│   ├── complete.wav
│   ├── correct.wav
│   └── incorrect.wav
└── tests/
    ├── test_desktop_game.py
    └── test_gradio_game.py
```

## 8. Authorship

**Developer:** Marcos Autuori

**GitHub:** https://github.com/MarcosAutuori

**Development assistance:**
- GitHub Copilot
- ChatGPT

## 9. License

This project is licensed under the MIT License.# Factorization Trainer

An interactive educational game developed by Marcos Autuori.

## Play in a browser (no dependencies)

Open `index.html` in your browser. Keep the `pygame_sounds` folder next to it
for sound effects. This is Interactive Factorization v1.5 EN.

On Ubuntu:

```bash
xdg-open index.html
```

## Desktop version (Python 3.14)

Clone the project and create a virtual environment. The desktop version uses
pygame-ce, which provides the same `pygame` import and publishes Python 3.14
wheels for Linux. It does not require NumPy, Gradio or simpleaudio.

```bash
git clone https://github.com/MarcosAutuori/factorization-trainer.git
cd factorization-trainer
sudo apt install python3-venv
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
python factorization_game.py
```

Use the on-screen keypad (2–10) to select two factors whose product equals
the chosen number. Sound files are generated automatically if they are missing.

## Optional Gradio version

The separate Gradio exercise retains its original divisor-selection rules
with a 150-second timer and plays target audio in the browser.

```bash
source .venv/bin/activate
python -m pip install -r requirements-gradio.txt
python factorization_gradio.py
```

Open the local URL printed in the terminal. The app uses Gradio 6 and
NumPy 2, with no simpleaudio dependency. The browser may require a click
before playing audio.

## Testing

After installing both sets of dependencies:

```bash
python -m unittest discover -s tests -v
```

## License

This project is licensed under the MIT License. See the LICENSE file for more details.
