#主程序 2 创建网络

import torch

from torch import nn
from  torch.nn import  functional as F


class Lenet5(nn.Module):

    #网络结构初始化——构造实例网络
    def __init__(self):
        super(Lenet5, self).__init__()
        #神经网络结构构造
        #卷积单元Sequential帮助我们构建神经网络结构
        self.conv_unit = nn.Sequential(
            #卷积层c1
            #kernel是卷积核的大小，stride=1是卷积核移动的步长，padding补0层的层数
            #x[32,3,32,32] out[32,6,28,28]
            nn.Conv2d(1,6,kernel_size=5,stride=1,padding=0),
            #池化层（平均池化）:
            #平均池化，不改变通道数量改变图片尺寸
            #out[32,6,28,28] out1[32,6,14,14]


            nn.AvgPool2d(kernel_size=2,stride=2,padding=0),
            #卷积层out1[32,6,14,14] out2[32,16,10,10]后两个参数是图片大小

            nn.Conv2d(6, 16, kernel_size=5, stride=1, padding=0),
            # 池化层（平均池化）
            #out2[32, 16, 10, 10] out3[32,16,5,5]
            nn.AvgPool2d(kernel_size=2, stride=2, padding=0),
        )
        #线性结构单元 打平32*16*5*5
        self.fc_uint = nn.Sequential(
            nn.Linear(256,120),#输入需要测试确定
            nn.ReLU(),
            nn.Linear(120,84),
            nn.ReLU(),
            nn.Linear(84,10),

        )
    def forward(self,x):
        batchsize = x.size(0)
        #x[32,3,32,32] conv_unit
        x =  self.conv_unit(x)
        #x[32,16*5*5]
        x = x.view(batchsize,-1)
        logits = self.fc_uint(x)
        return logits




def main():
    #实例化神经网络
    net = Lenet5()
    #放入测试图片
    tmp = torch.randn(2,1,28,28)
    out = net(tmp)
    print((out.shape))

if __name__ == '__main__':
    main()

