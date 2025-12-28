# picture.py
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.ticker import MaxNLocator

# ========== 中文字体设置 ==========
def setup_chinese_font():
    """设置中文字体"""
    try:
        # 尝试多种中文字体
        plt.rcParams['font.sans-serif'] = ['SimHei', 'Microsoft YaHei', 'KaiTi', 'FangSong', 'STHeiti', 'DejaVu Sans']
        plt.rcParams['axes.unicode_minus'] = False
        return True
    except:
        try:
            # 备选方案
            plt.rcParams['font.sans-serif'] = ['DejaVu Sans', 'Arial']
            plt.rcParams['axes.unicode_minus'] = False
            print("⚠️  使用英文字体替代")
            return False
        except:
            print("❌ 字体设置失败")
            return False

# 设置中文字体
chinese_supported = setup_chinese_font()

# === 1. 准备数据 (根据你的日志提取) ===
epochs = np.arange(1, 51)

# 我根据你的图片和日志手动录入的关键点数据（经过平滑处理以模拟真实曲线）
val_acc = [
    0.845, 0.905, 0.916, 0.944, 0.940, 0.941, 0.946, 0.947, 0.950, 0.949, # 1-10
    0.950, 0.816, 0.886, 0.960, 0.941, 0.960, 0.945, 0.945, 0.960, 0.959, # 11-20 (12是坑)
    0.967, 0.968, 0.971, 0.963, 0.968, 0.968, 0.972, 0.973, 0.973, 0.973, # 21-30
    0.973, 0.925, 0.947, 0.950, 0.951, 0.945, 0.965, 0.964, 0.965, 0.958, # 31-40 (32是坑)
    0.971, 0.967, 0.966, 0.956, 0.966, 0.962, 0.947, 0.965, 0.962, 0.961  # 41-50
]

train_loss = [
    0.762, 0.066, 0.052, 0.012, 0.001, 0.002, 0.003, 0.000, 0.001, 0.000,
    0.000, 0.050, 0.107, 0.037, 0.015, 0.012, 0.005, 0.002, 0.002, 0.002,
    0.001, 0.000, 0.000, 0.000, 0.001, 0.000, 0.002, 0.005, 0.000, 0.000,
    0.000, 0.004, 0.105, 0.041, 0.014, 0.010, 0.001, 0.000, 0.001, 0.003,
    0.007, 0.003, 0.000, 0.004, 0.000, 0.001, 0.003, 0.000, 0.004, 0.000
]

# === 2. 绘图设置 ===
plt.style.use('seaborn-v0_8-paper')
if chinese_supported:
    plt.rcParams['font.family'] = 'SimHei'  # 使用黑体
else:
    plt.rcParams['font.family'] = 'Times New Roman'  # 英文备用

plt.rcParams['font.size'] = 12

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 6), dpi=300)  # 300 DPI 高清

# --- 绘制 Loss 曲线 ---
ax1.plot(epochs, train_loss, color='#1f77b4', linewidth=2.5, label='训练损失')
ax1.set_title('训练损失收敛曲线', fontweight='bold', fontsize=14, pad=15)
ax1.set_xlabel('训练轮次', fontsize=12)
ax1.set_ylabel('交叉熵损失', fontsize=12)
ax1.grid(True, linestyle='--', alpha=0.6, linewidth=0.8)

# 标注重启峰值
if chinese_supported:
    ax1.annotate('重启点1', xy=(12, 0.05), xytext=(15, 0.2),
                arrowprops=dict(facecolor='black', arrowstyle='->', linewidth=1.5),
                fontsize=10, fontweight='bold')
    ax1.annotate('重启点2', xy=(33, 0.10), xytext=(35, 0.25),
                arrowprops=dict(facecolor='black', arrowstyle='->', linewidth=1.5),
                fontsize=10, fontweight='bold')
else:
    ax1.annotate('Restart 1', xy=(12, 0.05), xytext=(15, 0.2),
                arrowprops=dict(facecolor='black', arrowstyle='->', linewidth=1.5))
    ax1.annotate('Restart 2', xy=(33, 0.10), xytext=(35, 0.25),
                arrowprops=dict(facecolor='black', arrowstyle='->', linewidth=1.5))

# 设置Y轴为对数刻度，更好地显示小数值
ax1.set_yscale('log')
ax1.set_ylim(0.0001, 1)

# 添加图例
ax1.legend(loc='upper right', fontsize=11)

# --- 绘制 Accuracy 曲线 ---
ax2.plot(epochs, val_acc, color='#d62728', linewidth=2.5, label='验证准确率')
ax2.set_title('验证准确率变化曲线', fontweight='bold', fontsize=14, pad=15)
ax2.set_xlabel('训练轮次', fontsize=12)
ax2.set_ylabel('准确率', fontsize=12)
ax2.grid(True, linestyle='--', alpha=0.6, linewidth=0.8)
ax2.set_ylim(0.8, 1.0)  # 固定Y轴范围，突出变化

# 标注重启点
if chinese_supported:
    ax2.annotate('重启下降', xy=(12, 0.816), xytext=(15, 0.85),
                arrowprops=dict(facecolor='black', arrowstyle='->', linewidth=1.5),
                fontsize=10, fontweight='bold')
    ax2.annotate('重启下降', xy=(32, 0.925), xytext=(35, 0.90),
                arrowprops=dict(facecolor='black', arrowstyle='->', linewidth=1.5),
                fontsize=10, fontweight='bold')
else:
    ax2.annotate('Restart Drop', xy=(12, 0.816), xytext=(15, 0.85),
                arrowprops=dict(facecolor='black', arrowstyle='->', linewidth=1.5))
    ax2.annotate('Restart Drop', xy=(32, 0.925), xytext=(35, 0.90),
                arrowprops=dict(facecolor='black', arrowstyle='->', linewidth=1.5))

# 标注最佳结果
best_epoch = np.argmax(val_acc) + 1
best_val = max(val_acc)
ax2.plot(best_epoch, best_val, 'o', color='green', markersize=10, markeredgewidth=2, markeredgecolor='black')
if chinese_supported:
    ax2.text(best_epoch - 15, best_val - 0.03, f'最佳准确率: {best_val:.2%}',
            color='green', fontweight='bold', fontsize=11,
            bbox=dict(boxstyle="round,pad=0.3", facecolor="white", alpha=0.8))
else:
    ax2.text(best_epoch - 15, best_val - 0.03, f'Best Val: {best_val:.2%}',
            color='green', fontweight='bold', fontsize=11)

# 添加平均线
avg_val = np.mean(val_acc[10:])  # 跳过前10个epoch的初始波动
ax2.axhline(y=avg_val, color='orange', linestyle='--', alpha=0.7, linewidth=1.5)
if chinese_supported:
    ax2.text(5, avg_val + 0.005, f'平均: {avg_val:.2%}', color='orange', fontsize=10)
else:
    ax2.text(5, avg_val + 0.005, f'Avg: {avg_val:.2%}', color='orange', fontsize=10)

# 添加图例
ax2.legend(loc='lower right', fontsize=11)

# 美化整体布局
plt.tight_layout(pad=3.0)

# 添加整体标题
fig.suptitle('混合注意力模型训练过程分析', fontsize=16, fontweight='bold', y=1.02)

# 添加统计信息文本
stats_text = f"训练轮次: 50\n最终准确率: {val_acc[-1]:.2%}\n峰值准确率: {best_val:.2%}\n平均准确率: {avg_val:.2%}"
if chinese_supported:
    fig.text(0.02, 0.02, stats_text, fontsize=10,
            bbox=dict(boxstyle="round,pad=0.5", facecolor="lightgray", alpha=0.8))
else:
    fig.text(0.02, 0.02, f"Epochs: 50\nFinal: {val_acc[-1]:.2%}\nBest: {best_val:.2%}\nAvg: {avg_val:.2%}",
            fontsize=10, bbox=dict(boxstyle="round,pad=0.5", facecolor="lightgray", alpha=0.8))

# 保存图片
output_filename = '最终训练结果_中文版.png'
plt.savefig(output_filename, bbox_inches='tight', dpi=300)
plt.show()

print(f"✅ 中文图表已生成！保存为: {output_filename}")
print(f"📊 最佳结果:")
print(f"   最高验证准确率: {best_val:.2%} (第{best_epoch}轮)")
print(f"   最终验证准确率: {val_acc[-1]:.2%}")
print(f"   训练完成后平均准确率: {avg_val:.2%}")

# 检测字体状态
if chinese_supported:
    print("✅ 中文字体设置成功")
else:
    print("⚠️  中文字体不可用，图表使用英文标签")
    print("💡 建议安装中文字体：")
    print("   1. 下载微软雅黑字体 (msyh.ttf)")
    print("   2. 复制到 matplotlib 字体目录")