#主程序：1 导入数据 3 训练网络 4 测试验证
import  torch
from fsspec.spec import make_instance
from networkx.algorithms.similarity import optimize_graph_edit_distance
from torch.distributed.tensor.parallel import loss_parallel
#导入数据集（下载）
from  torchvision import datasets
#对数据作变形，变换
from torchvision import  transforms

#加载本地数据
from torch.utils.data import DataLoader
#常见神经网络模块
from torch import nn,optim
#导入自己构建的lenet5
from lenet import Lenet5
from torch import functional as F

#下载并导入数据
def main():
    bs = 32#一次处理的数据
    mnist_train = datasets.MNIST('../mnist', train=True,  #下载训练集
                                   transform=transforms.Compose([
                                     #将图片转化成32*32的特征图
                                       # transforms.Resize((32,32)),
                                       #将数据转化为tensor
                                       transforms.ToTensor(),
                                       transforms.Normalize((0.1307,), (0.3081,))
                                   ]), download=True)
    mnist_train = DataLoader(mnist_train,batch_size=bs,shuffle=True)
    mnist_test = datasets.MNIST('../mnist', train=False,  # 下载训练集
                                  transform=transforms.Compose([
                                       # 将图片转化成32*32的特征图
                                       # transforms.Resize((32, 32)),
                                       # 将数据转化为tensor
                                       transforms.ToTensor(),
                                      transforms.Normalize((0.1307,), (0.3081,))
                                   ]), download=True)
    mnist_test = DataLoader(mnist_test, batch_size=bs, shuffle=True)
    #对数据预览
    x,label = iter(mnist_train).__next__()
    print(x.shape,label.shape)

    #训练网络
    #实例化网络
    #设置gpu加速
    device = torch.device("cuda")

    model = Lenet5().to(device)
    #构建CrossEntropyloss损失函数（包含softmax），需要重新构建函数名，不能直接使用
    criteon = nn.CrossEntropyLoss().to(device)
    #构建优化器:优化器自己选择需要梯度的参数
    optimizer = optim.SGD(model.parameters(),lr = 0.001)
    #迭代训练集
    for epoch in range(5):
        for batchidx,(x,label) in enumerate(mnist_train):
            #将训练集放入lenet5
            x,label = x.to(device),label.to(device)
            logits = model(x)
            #计算loss === 计算交叉熵损失函数
            loss = criteon(logits,label)

            #优化迭代老三样
            #梯度清0
            optimizer.zero_grad()
            #梯度计算
            loss.backward()
            #梯度迭代更新
            optimizer.step()#何时停止，梯度不再更新

        print(epoch,loss.item())


        total_correct = 0
        total_num = 0
        for x,label in mnist_test:
            x,label = x.to(device),label.to(device)
            logits = model(x)
            #分类
            pred = logits.argmax(dim = 1)
            #预测分类和真实分类标签是否等于1，转换成浮点型，并求和，输出总的数量
            #32张图片对了几张
            correct = torch.eq(pred,label).float().sum().item()
            total_correct += correct
            total_num += x.size(0)

        acc = total_correct / total_num
        print(epoch,acc)
    import matplotlib.pyplot as plt  # 顶部导入也可以，这里方便看改动

    # 测试完成后，随机展示5张图片和预测结果
    model.eval()  # 切换到测试模式
    with torch.no_grad():  # 关闭梯度计算，加快速度
        # 取一个测试batch的数据
        x, label = next(iter(mnist_test))  # 从测试集中取一批数据
        x, label = x.to(device), label.to(device)
        logits = model(x)
        pred = logits.argmax(dim=1)  # 模型预测的标签

        # 转回CPU并准备可视化（取前5张）
        x = x.cpu().numpy()  # 图片数据：(32,1,28,28)
        label = label.cpu().numpy()  # 真实标签
        pred = pred.cpu().numpy()  # 预测标签

        # 画图
        plt.figure(figsize=(10, 3))  # 窗口大小
        for i in range(5):  # 显示5张图片
            plt.subplot(1, 5, i + 1)  # 1行5列的第i+1个位置
            # 取单通道图片（MNIST是灰度图），维度从(1,28,28)转(28,28)
            img = x[i][0]
            plt.imshow(img, cmap='gray')  # 灰度显示
            # 标题显示：真实标签 vs 预测标签
            plt.title(f"真: {label[i]}\n预: {pred[i]}")
            plt.axis('off')  # 关闭坐标轴
        plt.show()  # 显示图片





if __name__ == '__main__':
    main()

