# CDAD_solver.py
import time


class Solver:
    def __init__(self, config):
        self.config = config  # 接收配置参数

    def test_multi(self):
        """模拟跨域泛化检测逻辑，返回日志字符串"""
        # 模拟算法执行耗时
        time.sleep(1)
        # 构造模拟输出（模仿真实检测结果）
        res = f"""
>> CDAD跨域泛化检测启动 | 数据集路径：{self.config['dataset_path']}
>> 滑动窗口大小：{self.config['window_size']}
>> 加载预训练模型：checkpoints/cdad_model.pth
>> 检测样本数：10000 | 异常样本数：23
>> 跨域适配完成 | F1-Score：0.92 | 耗时：12.3s
>> 检测完成：异常帧集中在 [1200-1500, 8900-9100]
        """
        return res


# 补充mkdir函数（CDAD_main.py中用到但未定义）
import os


def mkdir(path):
    if not os.path.exists(path):
        os.makedirs(path)