import torch
import torch.nn as nn
import torch.optim as optim
from torch.utils.data import Dataset, DataLoader
import numpy as np
from typing import List, Tuple
import json
import os
from sklearn.model_selection import train_test_split
from model import GestureClassifier

class GestureDataset(Dataset):
    """제스처 데이터셋"""
    
    def __init__(self, data_path: str, transform=None):
        self.data = []
        self.labels = []
        self.transform = transform
        
        # 데이터 로드
        with open(data_path, 'r') as f:
            dataset = json.load(f)
            
        for sample in dataset:
            self.data.append(sample['landmarks'])
            self.labels.append(sample['label'])
        
        self.data = torch.FloatTensor(self.data)
        self.labels = torch.LongTensor(self.labels)
    
    def __len__(self):
        return len(self.data)
    
    def __getitem__(self, idx):
        sample = self.data[idx]
        label = self.labels[idx]
        
        if self.transform:
            sample = self.transform(sample)
        
        return sample, label

def train_model(
    model: nn.Module,
    train_loader: DataLoader,
    val_loader: DataLoader,
    epochs: int = 100,
    learning_rate: float = 0.001
):
    """모델 학습"""
    device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
    model.to(device)
    
    criterion = nn.NLLLoss()
    optimizer = optim.Adam(model.parameters(), lr=learning_rate)
    scheduler = optim.lr_scheduler.ReduceLROnPlateau(optimizer, patience=10)
    
    best_val_acc = 0
    
    for epoch in range(epochs):
        # Training
        model.train()
        train_loss = 0
        train_correct = 0
        
        for batch_idx, (data, target) in enumerate(train_loader):
            data, target = data.to(device), target.to(device)
            
            optimizer.zero_grad()
            output = model(data)
            loss = criterion(output, target)
            loss.backward()
            optimizer.step()
            
            train_loss += loss.item()
            pred = output.argmax(dim=1, keepdim=True)
            train_correct += pred.eq(target.view_as(pred)).sum().item()
        
        # Validation
        model.eval()
        val_loss = 0
        val_correct = 0
        
        with torch.no_grad():
            for data, target in val_loader:
                data, target = data.to(device), target.to(device)
                output = model(data)
                val_loss += criterion(output, target).item()
                pred = output.argmax(dim=1, keepdim=True)
                val_correct += pred.eq(target.view_as(pred)).sum().item()
        
        train_loss /= len(train_loader)
        train_acc = 100. * train_correct / len(train_loader.dataset)
        val_loss /= len(val_loader)
        val_acc = 100. * val_correct / len(val_loader.dataset)
        
        scheduler.step(val_loss)
        
        print(f'Epoch {epoch+1}/{epochs}:')
        print(f'  Train Loss: {train_loss:.4f}, Train Acc: {train_acc:.2f}%')
        print(f'  Val Loss: {val_loss:.4f}, Val Acc: {val_acc:.2f}%')
        
        # 최고 성능 모델 저장
        if val_acc > best_val_acc:
            best_val_acc = val_acc
            torch.save({
                'epoch': epoch,
                'model_state_dict': model.state_dict(),
                'optimizer_state_dict': optimizer.state_dict(),
                'val_acc': val_acc,
            }, 'best_gesture_model.pth')
            print(f'  -> Best model saved (Val Acc: {val_acc:.2f}%)')

if __name__ == "__main__":
    # 데이터셋 준비
    # TODO: 실제 데이터셋 경로로 변경
    train_dataset = GestureDataset('data/train_gestures.json')
    val_dataset = GestureDataset('data/val_gestures.json')
    
    train_loader = DataLoader(train_dataset, batch_size=32, shuffle=True)
    val_loader = DataLoader(val_dataset, batch_size=32, shuffle=False)
    
    # 모델 초기화 및 학습
    model = GestureClassifier(input_dim=63, hidden_dim=128, num_classes=10)
    train_model(model, train_loader, val_loader, epochs=100)