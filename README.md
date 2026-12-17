# Factorization Trainer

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
