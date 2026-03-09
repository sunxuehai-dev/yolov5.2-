import os

# 配置你的数据集路径（修改为实际路径）
dataset_paths = {
    "train": {
        "images": "data/MaskDataSet/train/images",
        "labels": "data/MaskDataSet/train/labels"
    },
    "valid": {
        "images": "data/MaskDataSet/valid/images",
        "labels": "data/MaskDataSet/valid/labels"
    }
}

# 存储需要删除的文件
to_delete = []

print("===== 数据集异常文件检查 =====")
for set_name, paths in dataset_paths.items():
    img_dir = paths["images"]
    label_dir = paths["labels"]

    # 遍历所有图片
    for img_file in os.listdir(img_dir):
        if not img_file.endswith(('.jpg', '.png', '.jpeg')):
            continue

        # 生成对应标注文件路径
        label_file = os.path.join(label_dir,
                                  img_file.replace('.jpg', '.txt').replace('.png', '.txt').replace('.jpeg', '.txt'))

        # 检查标注文件状态
        if not os.path.exists(label_file):
            print(f"❌ {set_name} 无标注：{img_file}")
            to_delete.append(os.path.join(img_dir, img_file))
        elif os.path.getsize(label_file) == 0:
            print(f"❌ {set_name} 空标注：{img_file}")
            to_delete.append(os.path.join(img_dir, img_file))
            to_delete.append(label_file)  # 同时删除空标注文件

# 确认并删除异常文件
if to_delete:
    print(f"\n===== 共找到 {len(to_delete)} 个异常文件 =====")
    confirm = input("是否删除这些异常文件？(y/n)：")
    if confirm.lower() == 'y':
        for file in to_delete:
            if os.path.exists(file):
                os.remove(file)
                print(f"已删除：{file}")
        print("✅ 异常文件清理完成！")
else:
    print("✅ 数据集无异常文件！")