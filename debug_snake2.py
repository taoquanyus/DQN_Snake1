from snake_game import SnakeGame

# 创建游戏实例
game = SnakeGame()
print(f"初始蛇位置: {list(game.snake)}")
print(f"初始eaten状态: {game.eaten}")

# 将食物放在蛇头的右边
head_pos = game.snake[-1]
print(f"初始蛇头位置: {head_pos}")
game.i, game.j = (head_pos[0], head_pos[1] + 1)
print(f"食物位置设为: ({game.i}, {game.j})")

# 在移动之前，eaten是False，所以移动时会执行popleft()
print(f"移动前eaten状态: {game.eaten}")

# 移动到食物位置
result = game.move(3)  # 方向3是向右
print(f"移动后蛇位置: {list(game.snake)}")
print(f"移动后eaten状态: {game.eaten}")
print(f"分数: {game.score}")
print(f"蛇长度: {len(game.snake)}")

# 再移动一次
print("\n--- 再移动一次 ---")
game.i, game.j = (15, 15)  # 放置一个远离当前位置的食物
print(f"移动前eaten状态: {game.eaten}")
result2 = game.move(3)  # 再向右移动
print(f"第二次移动后蛇位置: {list(game.snake)}")
print(f"第二次移动后eaten状态: {game.eaten}")
print(f"分数: {game.score}")
print(f"蛇长度: {len(game.snake)}")