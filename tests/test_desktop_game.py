import os
import unittest

os.environ.setdefault("SDL_VIDEODRIVER", "dummy")
os.environ.setdefault("SDL_AUDIODRIVER", "dummy")

import factorization_game as game


class DesktopTests(unittest.TestCase):
    def setUp(self):
        game.restart_game()

    def test_draw_and_reset(self):
        game.draw()
        game.selected_value = game.grid[0][0]
        game.selected_pos = (0, 0)
        game.selected_factors = [2, 5]
        game.check_answer()
        self.assertTrue(game.solved[0][0])
        game.restart_game()
        self.assertFalse(any(any(row) for row in game.solved))

    def test_wrong_answer(self):
        game.selected_value = game.grid[0][0]
        game.selected_pos = (0, 0)
        game.selected_factors = [2, 2]
        game.check_answer()
        self.assertFalse(game.solved[0][0])
        self.assertEqual(game.selected_factors, [])

    @classmethod
    def tearDownClass(cls):
        game.pygame.quit()


if __name__ == "__main__":
    unittest.main()
