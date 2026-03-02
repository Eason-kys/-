import os
import argparse
from torch.backends import cudnn
import os
import torch
import torch.nn as nn
import torch.nn.functional as F
from torch.autograd import Variable
import numpy as np
from solver import Solver
def DADN_main(config):
    cudnn.benchmark = True
    if (not os.path.exists(config.model_save_path)):
        mkdir(config.model_save_path)
    solver = Solver(vars(config))
    if config.mode == 'dynamic_inference':
        res_str = solver.DD_inference()
        return res_str