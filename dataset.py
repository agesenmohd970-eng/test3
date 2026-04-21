import os
from PIL import Image
import torch
from torch.utils.data import Dataset
import torchvision.transforms as T


class LovedaBinaryDataset(Dataset):
    def __init__(self, root_dir, split="Train"):
        self.image_dir = os.path.join(
            root_dir, split, "Rural", "images_png"
        )
        self.mask_dir = os.path.join(
            root_dir, split, "Rural", "masks"
        )

        self.image_names = sorted(os.listdir(self.image_dir))
        self.mask_names = sorted(os.listdir(self.mask_dir))

        assert len(self.image_names) == len(self.mask_names), \
            "图像和 mask 数量不一致"

        self.img_tf = T.Compose([
            T.ToTensor(),  # [0,1]
        ])

        self.mask_tf = T.Compose([
            T.ToTensor(),  # 0/255 → 0/1
        ])

    def __len__(self):
        return len(self.image_names)

    def __getitem__(self, idx):
        img_path = os.path.join(self.image_dir, self.image_names[idx])
        mask_path = os.path.join(self.mask_dir, self.mask_names[idx])

        image = Image.open(img_path).convert("RGB")
        mask = Image.open(mask_path).convert("L")

        image = self.img_tf(image)
        mask = self.mask_tf(mask)

        mask = (mask > 0).float()  # 保证是 0 / 1

        return image, mask
