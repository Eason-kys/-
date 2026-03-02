# NOAE_main.py
import os
import argparse
import torch
import numpy as np
# 假设你将新建一个专门处理对抗逻辑的 solver，或者在原有 solver 中补充
from NOAE_solver import NOAESolver 
import warnings
warnings.filterwarnings('ignore')

def NOAE_main(config):
    """
    NOAE 安全评估与加固主入口
    """
    if not os.path.exists(config.model_save_path):
        os.makedirs(config.model_save_path)
        
    solver = NOAESolver(vars(config))
    
    if config.mode == 'vulnerability_assessment':
        # 1. 脆弱性评估模式：生成 Noise-Optimized 对抗样本并测试 F1 剧降
        res_str = solver.generate_adversarial_examples_and_test()
        return res_str
        
    elif config.mode == 'had_defense':
        # 2. 鲁棒性加固模式：执行 Hybrid Adversarial Defense (HAD) 训练
        res_str = solver.train_with_had_augmentation()
        return res_str

    return "未知模式"

# 此处仅为独立测试使用
if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--mode', type=str, default='vulnerability_assessment', choices=['vulnerability_assessment', 'had_defense'])
    parser.add_argument('--model_save_path', type=str, default='checkpoints/')
    # ... 其他与你现有 DADN/CDAD 相同的参数 ...
    config = parser.parse_args()
    print(NOAE_main(config))