import torch
from torch.utils.data import DataLoader
import torch.nn as nn
import torch.optim as optim

from dataset import LovedaBinaryDataset
from model.unet import UNet


def train():
    device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
    print("Using device:", device)

    # 1. 准备数据
    dataset = LovedaBinaryDataset("data_bin", split="Train")
    loader = DataLoader(
        dataset,
        batch_size=2,
        shuffle=True,
        num_workers=0
    )

    # 2. 准备模型
    model = UNet(in_channels=3, out_channels=1).to(device)

    criterion = nn.BCEWithLogitsLoss()
    optimizer = optim.Adam(model.parameters(), lr=1e-4)

    epochs = 10

    # ---------------------------------------------------------
    # 修正点 1: 将训练循环缩进，放入 train() 函数内部
    # ---------------------------------------------------------
    for epoch in range(epochs):
        print(f"\n=== Epoch {epoch+1}/{epochs} start ===")
        model.train()
        epoch_loss = 0  # 初始化累计 loss

        # -----------------------------------------------------
        # 修正点 2: 修复了这里的缩进，使其与上一行对齐
        # -----------------------------------------------------
        for i, (imgs, masks) in enumerate(loader):
            print(f"  -> batch {i+1}/{len(loader)} loaded")

            imgs = imgs.to(device)
            masks = masks.to(device)

            preds = model(imgs)
            loss = criterion(preds, masks)

            optimizer.zero_grad()
            loss.backward()
            optimizer.step()

            # -------------------------------------------------
            # 修正点 3: 将 total_loss 改为 epoch_loss
            # -------------------------------------------------
            epoch_loss += loss.item()

        # 计算平均 loss
        avg_loss = epoch_loss / len(loader)
        print(f"Epoch [{epoch+1}/{epochs}]  Loss: {avg_loss:.4f}")

    # 保存模型
    torch.save(model.state_dict(), "unet_rural.pth")
    print("模型已保存为 unet_rural.pth")


if __name__ == "__main__":
    train()