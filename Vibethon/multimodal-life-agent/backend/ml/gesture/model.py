import torch
import torch.nn as nn
import torch.nn.functional as F
from typing import List, Tuple, Optional
import numpy as np

class GestureClassifier(nn.Module):
    """손 랜드마크 기반 제스처 분류 모델"""
    
    def __init__(self, input_dim: int = 63, hidden_dim: int = 128, num_classes: int = 10):
        super(GestureClassifier, self).__init__()
        
        # 21개 랜드마크 x 3차원 (x, y, z) = 63
        self.fc1 = nn.Linear(input_dim, hidden_dim)
        self.bn1 = nn.BatchNorm1d(hidden_dim)
        self.dropout1 = nn.Dropout(0.3)
        
        self.fc2 = nn.Linear(hidden_dim, hidden_dim // 2)
        self.bn2 = nn.BatchNorm1d(hidden_dim // 2)
        self.dropout2 = nn.Dropout(0.3)
        
        self.fc3 = nn.Linear(hidden_dim // 2, num_classes)
        
    def forward(self, x):
        x = F.relu(self.bn1(self.fc1(x)))
        x = self.dropout1(x)
        
        x = F.relu(self.bn2(self.fc2(x)))
        x = self.dropout2(x)
        
        x = self.fc3(x)
        return F.log_softmax(x, dim=1)

class GestureRecognizer:
    """제스처 인식 래퍼 클래스"""
    
    GESTURE_LABELS = {
        0: "none",
        1: "pointing",      # 포인팅
        2: "v_sign",        # V 사인
        3: "fist",          # 주먹
        4: "pinch",         # 핀치
        5: "swipe_left",    # 왼쪽 스와이프
        6: "swipe_right",   # 오른쪽 스와이프
        7: "stop",          # 정지
        8: "wave",          # 손 흔들기
        9: "thumbs_up"      # 엄지 척
    }
    
    def __init__(self, model_path: Optional[str] = None):
        self.model = GestureClassifier()
        self.device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
        self.model.to(self.device)
        
        if model_path:
            self.load_model(model_path)
    
    def load_model(self, model_path: str):
        """학습된 모델 로드"""
        checkpoint = torch.load(model_path, map_location=self.device)
        self.model.load_state_dict(checkpoint['model_state_dict'])
        self.model.eval()
    
    def preprocess_landmarks(self, landmarks: List[Tuple[float, float, float]]) -> torch.Tensor:
        """MediaPipe 랜드마크를 모델 입력 형태로 변환"""
        # 정규화 및 평탄화
        flat_landmarks = []
        for landmark in landmarks:
            flat_landmarks.extend(landmark)
        
        tensor = torch.FloatTensor(flat_landmarks).unsqueeze(0)
        return tensor.to(self.device)
    
    def predict(self, landmarks: List[Tuple[float, float, float]]) -> Tuple[str, float]:
        """제스처 예측"""
        with torch.no_grad():
            input_tensor = self.preprocess_landmarks(landmarks)
            output = self.model(input_tensor)
            probs = torch.exp(output)
            
            confidence, predicted = torch.max(probs, 1)
            gesture_label = self.GESTURE_LABELS[predicted.item()]
            
            return gesture_label, confidence.item()