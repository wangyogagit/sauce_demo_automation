def test_flaky():
    import random
    assert random.choice([True, False])   # 50 % 概率失败