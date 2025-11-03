from snake_game import SnakeGame

# 创建游戏实例
game = SnakeGame()
print(f"初始分数: {game.score}")
print(f"初始蛇长度: {len(game.snake)}")
print(f"初始时间: {game.time}")
print(f"初始eaten状态: {game.eaten}")
print(f"蛇位置: {list(game.snake)}")
print(f"食物位置: ({game.i}, {game.j})")

# 将食物放在蛇头的右边
head_pos = game.snake[-1]
game.i, game.j = (head_pos[0], head_pos[1] + 1)
print(f"修改后食物位置: ({game.i}, {game.j})")

# 移动到食物位置
result = game.move(3)  # 方向3是向右
print(f"移动结果: {result}")
print(f"分数: {game.score}")
print(f"蛇长度: {len(game.snake)}")
print(f"时间: {game.time}")
print(f"eaten状态: {game.eaten}")
print(f"蛇位置: {list(game.snake)}")
print(f"当前食物位置: ({game.i}, {game.j})")