import math #导入数学工具

class Rect:
    #创建rect类，只负责放装甲板这一矩形的数据
    def __init__(self, id, color, x, y, width, height):
        self.id = id
        self.color = color
        self.x = x
        self.y = y
        self.width = width
        self.height = height

class Armor:
    def __init__(self, id, color, x, y, width, height):
        self.rect = Rect(id, color, x, y, width, height)
#实例化，将rect类的矩形信息传到armor类中
    def armor_color(self):
        if self.rect.color == 0:
            return "蓝"
        else:
            return "红"

    def central_point(self):
        cx = self.rect.x + self.rect.width / 2
        cy = self.rect.y + self.rect.height / 2
        return (cx, cy)#中心点计算

    def diagonal(self):
         length = math.sqrt(self.rect.width ** 2 + self.rect.height ** 2)
         return round(length, 2)#调用对角线计算函数

    def armor_points(self):
        x, y, w, h = self.rect.x, self.rect.y, self.rect.width, self.rect.height
        points = [
            (x, y),
            (x + w, y),
            (x + w, y + h),
            (x, y + h)
        ]
        return points

def main():
    id, color = map(int, input("ID, COLOR:").split())

    # 输入第二行数据：x, y, width, height
    x, y, width, height = map(float, input("x, y, width, height:").split())

    armor = Armor(id, color, x, y, width, height)

    # 输出结果
    print(f"ID:{armor.rect.id}   颜色：{armor.armor_color()}")
    center = armor.central_point()
    diag_len = armor.diagonal()
    print(f"({center[0]},{center[1]}) 长度：{diag_len:.2f}")
    points = armor.armor_points()
    print(points)

if __name__ == "__main__":
    main()
