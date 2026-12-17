"""Optional Gradio factorization exercise by Marcos Autuori."""

import math
import time
import random

import numpy as np


class FactorizationGame:
    DURATION = 150
    SAMPLE_RATE = 44100

    def __init__(self):
        self.score = 0
        self.start_time = None
        self.numbers = list(range(2, 11))
        self.target_number = None
        self.sound_buffer = None

    def generate_sound(self, number):
        frequency = 440 + (number - 2) * 20
        t = np.arange(self.SAMPLE_RATE // 2) / self.SAMPLE_RATE
        self.sound_buffer = (np.sin(2 * np.pi * frequency * t) * 16383).astype(np.int16)

    def generate_target(self):
        self.target_number = random.choice(self.numbers)
        self.generate_sound(self.target_number)

    def factorize(self, num):
        # Preserve the original exercise: choose one of the first three divisors.
        return [i for i in range(2, num + 1) if num % i == 0][:3]

    def start_game(self):
        self.start_time = time.monotonic()
        self.score = 0
        self.generate_target()

    def get_time_remaining(self):
        if self.start_time is None:
            return self.DURATION
        return max(0, math.ceil(self.DURATION - (time.monotonic() - self.start_time)))

    def check_answer(self, number):
        if self.target_number is None or self.start_time is None:
            return "Start a new game first."
        if self.get_time_remaining() == 0:
            return "Time is up! Reset to play again."
        if number in self.factorize(self.target_number):
            feedback = "Correct!"
            self.score += 1
        else:
            feedback = "Incorrect."
        self.generate_target()
        return feedback

    def get_game_state(self):
        return self.target_number, self.get_time_remaining(), self.score

    def audio(self):
        if self.sound_buffer is not None:
            return self.SAMPLE_RATE, self.sound_buffer
        return None


def build_app():
    import gradio as gr

    def reset_game():
        game = FactorizationGame()
        game.start_game()
        return game, *game.get_game_state(), "Select a divisor.", game.audio()

    def answer(number, game):
        if game is None:
            return reset_game()
        feedback = game.check_answer(number)
        audio = game.audio() if game.get_time_remaining() > 0 else None
        return game, *game.get_game_state(), feedback, audio

    def tick(game):
        if game is None:
            return gr.skip(), gr.skip()
        remaining = game.get_time_remaining()
        return remaining, "Time is up! Reset to play again." if not remaining else gr.skip()

    def bind_number(number):
        def callback(game):
            return answer(number, game)
        return callback

    with gr.Blocks() as demo:
        game = gr.State(None)
        gr.Markdown("# Factorization Game")
        with gr.Row():
            target_display = gr.Number(label="Target Number", interactive=False)
            time_display = gr.Number(label="Time Remaining (s)", interactive=False)
            score_display = gr.Number(label="Score", interactive=False)
        feedback = gr.Textbox(label="Feedback", interactive=False)
        audio = gr.Audio(label="Target sound", autoplay=True, interactive=False, format="wav")
        outputs = [game, target_display, time_display, score_display, feedback, audio]
        with gr.Row():
            for number in range(2, 11):
                gr.Button(str(number)).click(
                    fn=bind_number(number), inputs=[game], outputs=outputs
                )
        gr.Button("Reset Game").click(reset_game, outputs=outputs)
        demo.load(reset_game, outputs=outputs)
        gr.Timer(1).tick(tick, inputs=[game], outputs=[time_display, feedback])

    return demo


if __name__ == "__main__":
    build_app().launch()
