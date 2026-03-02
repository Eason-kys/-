import sys
import argparse
import numpy as np
from torch.backends import cudnn
import os
import torch
import torch.nn as nn
import torch.nn.functional as F
from torch.autograd import Variable
import numpy as np
from CDAD_solver import Solver
import time
import warnings
warnings.filterwarnings('ignore')
def CDAD_main(config):
    cudnn.benchmark = True
    if (not os.path.exists(config.model_save_path)):
        mkdir(config.model_save_path)
    solver = Solver(vars(config))    elif config.mode == 'test_multi':
        res_str = solver.test_multi()
        return res_str
    return solver