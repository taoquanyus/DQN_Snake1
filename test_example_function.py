import unittest
from example_function import add_numbers, is_even

class TestExampleFunction(unittest.TestCase):
    """测试 example_function 模块中的函数"""

    def test_add_numbers_positive(self):
        """测试 add_numbers 函数处理正数"""
        result = add_numbers(3, 5)
        self.assertEqual(result, 8)

    def test_add_numbers_negative(self):
        """测试 add_numbers 函数处理负数"""
        result = add_numbers(-1, -1)
        self.assertEqual(result, -2)

    def test_add_numbers_mixed(self):
        """测试 add_numbers 函数处理正负数混合"""
        result = add_numbers(10, -5)
        self.assertEqual(result, 5)

    def test_is_even_true(self):
        """测试 is_even 函数判断偶数"""
        self.assertTrue(is_even(4))

    def test_is_even_false(self):
        """测试 is_even 函数判断奇数"""
        self.assertFalse(is_even(5))

    def test_is_even_zero(self):
        """测试 is_even 函数判断零（偶数）"""
        self.assertTrue(is_even(0))

if __name__ == '__main__':
    unittest.main()