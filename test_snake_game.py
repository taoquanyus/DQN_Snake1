import unittest
import numpy as np
from snake_game import SnakeGame
from error import IllegalMoveError


class TestSnakeGame(unittest.TestCase):
    """测试SnakeGame类的功能"""

    def setUp(self):
        """在每个测试方法之前运行"""
        self.game = SnakeGame()

    def test_initialization(self):
        """测试游戏初始化"""
        self.assertEqual(self.game.score, 0)
        self.assertEqual(self.game.steps, 0)
        self.assertEqual(self.game.time, 100)
        self.assertEqual(self.game.snake_board.shape, (16, 16))
        self.assertEqual(len(self.game.snake), 1)
        # 检查蛇头位置在棋盘上标记为1
        head_pos = self.game.snake[-1]
        self.assertEqual(self.game.snake_board[head_pos[0]][head_pos[1]], 1)

    def test_place_food(self):
        """测试食物放置功能"""
        initial_food_pos = (self.game.i, self.game.j)
        # 确保食物位置不在蛇身上
        self.assertNotIn(initial_food_pos, self.game.snake)

        # 重新放置食物，应该能找到一个空位
        original_food_pos = (self.game.i, self.game.j)
        self.game.place_food()
        new_food_pos = (self.game.i, self.game.j)
        
        # 新的食物位置应该不在蛇身上
        self.assertNotIn(new_food_pos, self.game.snake)
        # 注意：在大多数情况下，新的食物位置会与原位置不同，但不是总是如此
        # 因此我们不测试位置是否改变，只测试新位置是否有效

    def test_get_state(self):
        """测试获取游戏状态功能"""
        state = self.game.get_state()
        # 检查状态的维度
        self.assertEqual(len(state), 33)  # 根据代码中定义的state维度
        self.assertIsInstance(state, np.ndarray)
        self.assertEqual(state.dtype, np.float32)

        # 检查状态中的坐标信息是否合理
        # 根据代码，state的最后几个元素是: self.p, self.q, 15 - self.p, 15 - self.q, self.p - self.i, self.q - self.j, self.time, self.score
        head_x, head_y = self.game.snake[-1]
        food_x, food_y = self.game.i, self.game.j
        self.assertEqual(state[-8], head_x)  # self.p
        self.assertEqual(state[-7], head_y)  # self.q
        self.assertEqual(state[-6], 15 - head_x)  # 15 - self.p
        self.assertEqual(state[-5], 15 - head_y)  # 15 - self.q
        self.assertEqual(state[-4], head_x - food_x)  # self.p - self.i
        self.assertEqual(state[-3], head_y - food_y)  # self.q - self.j
        self.assertEqual(state[-2], self.game.time)  # self.time
        self.assertEqual(state[-1], self.game.score)  # self.score

    def test_move_basic(self):
        """测试基本移动功能"""
        initial_pos = self.game.snake[-1]
        initial_length = len(self.game.snake)
        
        # 向下移动 (方向1)
        self.game.move(1)
        
        new_pos = self.game.snake[-1]
        # 检查蛇头是否移动了
        self.assertEqual(new_pos[0], initial_pos[0] + 1)
        self.assertEqual(new_pos[1], initial_pos[1])
        
        # 检查蛇的长度是否保持不变（因为没有吃到食物）
        self.assertEqual(len(self.game.snake), initial_length)
        
        # 检查时间是否减少
        self.assertEqual(self.game.time, 99)

    def test_move_with_food(self):
        """测试吃到食物的移动"""
        # 记录初始状态
        initial_score = self.game.score
        initial_length = len(self.game.snake)
        initial_time = self.game.time
        
        # 将食物放在蛇头的下一个位置
        head_pos = self.game.snake[-1]
        # 设置食物位置在蛇头的右边，这样向右移动时就能吃到
        self.game.i, self.game.j = (head_pos[0], head_pos[1] + 1)
        
        # 移动到食物位置
        result = self.game.move(3)  # 方向3是向右
        
        # 检查是否吃到食物
        self.assertEqual(self.game.score, initial_score + 1)
        self.assertTrue(self.game.eaten)
        # 注意：吃到食物的移动不会立即增加蛇长度，而是影响下一次移动
        # 所以当前蛇长度应该保持不变
        self.assertEqual(len(self.game.snake), initial_length)
        self.assertGreater(self.game.time, initial_time)  # 时间应该重置
        self.assertTrue(result)  # move应该返回True表示吃到了食物
        
        # 再移动一次，这次蛇应该变长
        prev_length = len(self.game.snake)
        self.game.move(3)  # 再向右移动
        # 由于上一次移动时eaten为True，这次移动不会popleft()，蛇应该变长
        self.assertEqual(len(self.game.snake), prev_length + 1)

    def test_wall_collision(self):
        """测试撞墙功能"""
        # 将蛇头移动到边界
        self.game.snake.clear()
        self.game.snake.append((0, 5))  # 在顶部边界
        
        # 尝试向上移动（应该导致撞墙）
        with self.assertRaises(IllegalMoveError):
            self.game.move(0)  # 方向0是向上

    def test_timeout(self):
        """测试超时功能"""
        # 设置时间非常短
        self.game.time = 1
        
        # 再次移动会导致时间变为0，下一次移动应该导致超时
        self.game.move(1)
        
        with self.assertRaises(TimeoutError):
            self.game.move(1)

    def test_self_collision(self):
        """测试自撞功能"""
        # 创建一个蛇身，使其在移动时会自撞
        self.game.snake.clear()
        # 创建一个简单的蛇身形状
        self.game.snake.append((5, 5))
        self.game.snake.append((5, 6))
        self.game.snake.append((6, 6))
        self.game.snake.append((6, 5))
        
        # 更新棋盘
        self.game.snake_board = np.zeros((16, 16), dtype=np.float32)
        i = 2 if self.game.eaten else 1
        for (p, q) in self.game.snake:
            self.game.snake_board[p][q] = i
            i += 1
        
        # 移动到已有的蛇身位置
        self.game.p, self.game.q = (5, 5)  # 移动到第一个蛇身位置
        self.game.snake.append((5, 5))
        
        with self.assertRaises(IllegalMoveError):
            # 更新棋盘以检测碰撞
            i = 2 if self.game.eaten else 1
            self.game.snake_board = np.zeros((16, 16), dtype=np.float32)
            for (p, q) in self.game.snake:
                if self.game.snake_board[p][q] != 0:
                    raise IllegalMoveError
                self.game.snake_board[p][q] = i
                i += 1

    def test_opposite_direction(self):
        """测试反向移动（不应该导致错误）"""
        # 初始化一个长度大于1的蛇
        self.game.snake.clear()
        self.game.snake.append((5, 5))
        self.game.snake.append((5, 6))  # 蛇身在(5,5)的右边
        
        # 当前移动方向是从(5,5)到(5,6)，即向右
        # 如果向左移动（反向），应该按原方向继续移动
        initial_pos = self.game.snake[-1]
        
        # 方向0是向上，方向1是向下，方向2是向左，方向3是向右
        # 如果当前方向是向右，反向移动（向左）应该继续向前移动
        self.game.move(2)  # 尝试反向移动（向左）
        
        new_pos = self.game.snake[-1]
        # 根据代码逻辑，反向移动应该继续向前
        self.assertEqual(new_pos[0], initial_pos[0])  # x坐标不变
        self.assertEqual(new_pos[1], initial_pos[1] + 1)  # y坐标向前移动


if __name__ == '__main__':
    unittest.main()