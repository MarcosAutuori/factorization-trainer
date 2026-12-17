import unittest
from unittest.mock import patch

from factorization_gradio import FactorizationGame, build_app


class GameTests(unittest.TestCase):
    def test_correct_and_incorrect(self):
        game = FactorizationGame()
        with patch("factorization_gradio.random.choice", return_value=6):
            game.start_game()
            self.assertEqual(game.get_game_state(), (6, 150, 0))
            self.assertEqual(game.check_answer(2), "Correct!")
            self.assertEqual(game.score, 1)
            self.assertEqual(game.check_answer(5), "Incorrect.")
            self.assertEqual(game.score, 1)

    def test_timeout(self):
        game = FactorizationGame()
        with patch("factorization_gradio.time.monotonic", return_value=0):
            game.start_game()
        with patch("factorization_gradio.time.monotonic", return_value=150):
            self.assertEqual(game.get_time_remaining(), 0)
            self.assertIn("Time is up", game.check_answer(2))
            self.assertEqual(game.score, 0)

    def test_audio(self):
        game = FactorizationGame()
        game.start_game()
        sample_rate, samples = game.audio()
        self.assertEqual(sample_rate, 44100)
        self.assertEqual(samples.shape, (22050,))
        self.assertEqual(str(samples.dtype), "int16")

    def test_gradio_build(self):
        demo = build_app()
        self.assertIsNotNone(demo.get_config_file())
        demo.close()


if __name__ == "__main__":
    unittest.main()
