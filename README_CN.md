# rembg-enhanced

> 针对 [rembg](https://github.com/danielgatis/rembg) 特定边界情况的轻量级增强层

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python 3.8+](https://img.shields.io/badge/python-3.8+-blue.svg)](https://www.python.org/downloads/)

[English](README.md) | 简体中文

---

## 🎯 问题描述（真实用户痛点）

如果你用过 rembg 做背景移除，可能遇到过这些令人沮丧的问题：

### 问题 #1：白色物体被错误移除 ❌

```
问题：白色蜡烛、陶瓷、羽毛（在白色背景上）
结果：AI 无法区分白色前景和白色背景
状态：已在 rembg Issues #541、#382 中记录
影响：约 30-40% 的电商产品（家居用品、化妆品）
```

**案例**：一张白色蜡烛照片 → rembg 把蜡烛本身的部分也删掉了

### 问题 #2：环形物体中间的洞是白色 ❌

```
问题：戒指、手链、耳环的中心空洞
结果：空洞变成白色/透明（不想要）
现有解决方案：手动用 Photoshop 克隆工具（耗时）
影响：珠宝电商、时尚摄影
```

**案例**：一个粉色手链 → rembg 在中间留下一个白色圆圈

---

## ✨ 解决方案

rembg-enhanced 在调用 rembg 之前添加了 **~120 行智能检测逻辑**：

1. **检测物体类型**（白色物体 / 环形物体 / 普通物体）
2. **相应调整参数**
3. **调用 rembg** 完成实际的繁重工作（95% 的工作量）

**结果**：在 19 个测试用例上达到 100% 成功率（白色物体、环形物体、彩色物体、透明物体）

---

## ⚠️ 重要声明

**本项目构建在优秀的 [rembg](https://github.com/danielgatis/rembg) 库之上。**

- **95% 的背景移除工作由 rembg 完成**（由 [Daniel Gatis](https://github.com/danielgatis) 创建）
- **我们贡献了约 5% 的算法逻辑**用于物体类型检测
- **这不是替代品** - 只是针对特定边界情况的小型增强层
- **核心 AI 工作的所有功劳属于 rembg** - 请为[原始仓库](https://github.com/danielgatis/rembg)点赞 ⭐

---

## 🧑‍💻 谁开发的？

这个项目由一位**非程序员**在 **Claude AI**（Anthropic）的帮助下创建。

**开发故事：**
- **问题**：AI 生成的产品图片（白色蜡烛、粉色手链）背景移除失败
- **研究**：发现 rembg GitHub Issues #541、#382 记录了相同问题
- **解决**：经过 V1 → V2 → V3 算法测试，达到 100% 成功（19/19 测试用例）
- **时间**：与 Claude 迭代调试约 3 小时
- **代码**：约 120 行原创检测逻辑 + rembg 包装器

这是 **AI 辅助编程**的一个例子 - 展示非程序员也能在 AI 帮助下解决真实技术问题。

---

## 📊 创新点是什么？

### 凸包缺陷理论的新应用

我们应用了**凸包缺陷理论**（传统上只用于手势识别/手指计数）来区分：

- **纯白色物体**（蜡烛、陶瓷）→ 保护不被删除
- **环形物体**（手链、戒指）→ 移除中心空洞

**据我们所知，这是该技术首次应用于背景移除领域。**

```python
# 简化算法（完整代码见 rembg_enhanced.py）

def is_ring_shaped_object(image):
    """使用凸包缺陷检测环形物体（手指计数算法）"""
    1. 提取有色区域（HSV 中 S > 30）
    2. 找到最大轮廓
    3. 计算凸包
    4. 计算凸包缺陷  # ← 关键创新
    5. 如果 max_defect > 半径的 15% → 是环形物体！

def is_white_dominant_object(image):
    """使用 HSV 色彩空间检测白色物体"""
    1. 首先检查是否为环形（排除假阳性）
    2. 转换为 HSV，检测白色区域（S < 60，V > 180）
    3. 检查中心区域的白色比例
    4. 如果中心 > 50% 为白色 → 是白色物体！

def remove_background(image):
    """主包装函数"""
    1. 检测物体类型（白色 / 环形 / 普通）
    2. 调整 rembg 参数（阈值、alpha matting）
    3. 调用 rembg ← 这完成了 95% 的工作
    4. 返回结果
```

---

## 📦 安装

```bash
pip install rembg pillow opencv-python numpy
```

**下载本仓库：**
```bash
git clone https://github.com/xisheng687/rembg-enhanced.git
cd rembg-enhanced
```

---

## 🔧 使用方法

### 基础用法（一行代码）

```python
from rembg_enhanced import remove_background

# 简单一行
result = remove_background('input.jpg', 'output.png')
print(f"成功: {result['success']}")
print(f"耗时: {result['processing_time']}秒")
```

### 高级用法

```python
from rembg_enhanced import RembgEnhanced

enhancer = RembgEnhanced()

# 自定义参数
result = enhancer.remove_background(
    input_path='product.jpg',
    output_path='product_nobg.png',
    model='u2net',              # 或 'u2netp'、'u2net_human_seg'、'isnet-general-use'
    alpha_matting=True,         # 更好的边缘（较慢）
    post_process_mask=True      # 更平滑的边缘
)

if result['success']:
    print(f"✅ 已保存到: {result['output_path']}")
    print(f"⏱️  处理耗时: {result['processing_time']}秒")
else:
    print(f"❌ 错误: {result['error']}")
```

---

## 🧪 测试结果

在 4 个类别的 19 张图片上测试：

| 类别 | 测试用例 | 成功率 | 示例 |
|------|----------|--------|------|
| **白色物体** | 8 张图片 | ✅ 100% (8/8) | 蜡烛、莲花、羽毛、贝壳、花瓶、石头 |
| **环形物体** | 1 张图片 | ✅ 100% (1/1) | 粉色水晶手链（空洞已移除）|
| **彩色物体** | 8 张图片 | ✅ 100% (8/8) | 玫瑰、茶杯、水晶、瓶子 |
| **透明物体** | 2 张图片 | ✅ 100% (2/2) | 水晶吊坠（高光已保留）|
| **总计** | **19 张图片** | **✅ 100%** | **平均：每张 1.99 秒** |

---

## 📊 对比

| 工具 | 白色物体 | 环形空洞 | 速度 | 费用 | 开源 |
|------|----------|----------|------|------|------|
| **rembg-enhanced** | ✅ 已保护 | ✅ 已移除 | ~2秒 | 免费 | MIT |
| rembg（原版）| ❌ 被删除 | ❌ 保留 | ~2秒 | 免费 | MIT |
| Remove.bg | ⚠️ 部分 | ✅ 已移除 | ~1秒 | $9-39/月 | ❌ |
| Photoshop 手动 | ✅ 完美 | ✅ 完美 | ~5分钟 | $20/月 | ❌ |

---

## 🎓 使用场景

### 1. 电商产品摄影
- **白色产品**：蜡烛、陶瓷、家居用品（占 SKU 的 30-40%）
- **珠宝首饰**：戒指、手链、耳环（高价值商品）
- **平台要求**：Amazon/eBay 要求白色/透明背景

### 2. AI 生成图片
- **Midjourney/DALL-E**：经常生成白色物体
- **需求**：用于合成的透明背景

### 3. 内容创作
- **营销**：广告用的产品剪影
- **社交媒体**：帖子的干净背景
- **印刷**：目录准备

---

## 🙏 致谢

### 核心依赖（站在巨人的肩膀上）

1. **[rembg](https://github.com/danielgatis/rembg)**（MIT 许可证）by Daniel Gatis
   - **真正的明星** - 完成 95% 的背景移除工作
   - 基于 U2-Net 深度学习模型（21,000+ GitHub stars）
   - **没有它，我们的项目不会存在**

2. **[OpenCV](https://opencv.org/)**（Apache 2.0）
   - 凸包和轮廓分析算法
   - HSV 色彩空间转换

3. **[Pillow](https://python-pillow.org/)**（HPND 许可证）
   - 图像 I/O 和操作

4. **[NumPy](https://numpy.org/)**（BSD 许可证）
   - 图像数组的数值运算

### 灵感来源

- **问题发现**：rembg GitHub Issues [#541](https://github.com/danielgatis/rembg/issues/541)、[#382](https://github.com/danielgatis/rembg/issues/382)
- **算法灵感**：OpenCV 的[凸包教程](https://docs.opencv.org/4.x/d7/d1d/tutorial_hull.html)
- **AI 辅助**：Claude AI（Anthropic）用于代码生成和调试

---

## 💡 我们的贡献（诚实地说）

我们编写了大约 **120 行算法逻辑**：

| 组件 | 行数 | 用途 |
|------|------|------|
| `is_ring_shaped_object()` | ~60 | 凸包缺陷检测 |
| `is_white_dominant_object()` | ~50 | 基于 HSV 的白色物体检测 |
| 参数调整逻辑 | ~10 | 自适应 rembg 参数调优 |
| **原创代码总计** | **~120** | 我们的实际贡献 |

**创新不在于代码量** - 而在于将凸包缺陷（手指计数算法）应用于背景移除的**思路**。

---

## 📝 许可证

MIT 许可证 - 与 rembg 相同

**重要**：虽然我们的代码是原创的，但没有 rembg，这个项目不会存在。

请考虑为两个仓库点赞 ⭐：
- **[rembg](https://github.com/danielgatis/rembg)** - 基础（95% 的工作）
- **[rembg-enhanced](https://github.com/xisheng687/rembg-enhanced)** - 我们的小增强（5%）

---

## 🤝 贡献

欢迎贡献！这个项目也是 AI 辅助编程的一个学习示例。

**改进想法：**
- [ ] 批量处理支持
- [ ] 命令行界面（CLI）
- [ ] Docker 容器
- [ ] 更多边界情况测试
- [ ] 性能优化
- [ ] 支持更多 rembg 模型（isnet-general-use 等）

---

## 📮 联系与支持

- **Issues**：[GitHub Issues](https://github.com/xisheng687/rembg-enhanced/issues)
- **Discussions**：[GitHub Discussions](https://github.com/xisheng687/rembg-enhanced/discussions)
- **原始 rembg**：[danielgatis/rembg](https://github.com/danielgatis/rembg)

---

## 🌟 Star 历史

如果这对你有帮助，请考虑为两者点赞 ⭐：

1. **[rembg](https://github.com/danielgatis/rembg)** - 令人惊叹的基础
2. **本仓库** - 我们针对边界情况的小增强

---

**由非程序员 + Claude AI 用 💡 制作**

*这个项目展示了在 AI 的帮助下，任何人都能解决真实的技术问题 - 即使没有传统的编程技能。*

---

## 🔗 另见

- [rembg](https://github.com/danielgatis/rembg) - 核心库（⭐ 21k+ stars）
- [rembg Issues #541](https://github.com/danielgatis/rembg/issues/541) - 白色背景问题
- [rembg Issues #382](https://github.com/danielgatis/rembg/issues/382) - 白色物体检测
- [OpenCV 凸包](https://docs.opencv.org/4.x/d7/d1d/tutorial_hull.html) - 算法参考
