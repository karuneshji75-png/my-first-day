from fastapi import APIRouter, WebSocket, WebSocketDisconnect
from typing import Dict, Any
import json
import cv2
import numpy as np
import base64

router = APIRouter()

class GestureManager:
    def __init__(self):
        self.active_connections: list[WebSocket] = []
    
    async def connect(self, websocket: WebSocket):
        await websocket.accept()
        self.active_connections.append(websocket)
    
    def disconnect(self, websocket: WebSocket):
        self.active_connections.remove(websocket)
    
    async def process_frame(self, frame_data: str) -> Dict[str, Any]:
        # Base64 디코딩 및 이미지 처리
        # TODO: MediaPipe 손 추적 구현
        # TODO: 제스처 분류 모델 적용
        
        return {
            "gesture": "none",
            "confidence": 0.0,
            "landmarks": []
        }

gesture_manager = GestureManager()

@router.websocket("/ws")
async def websocket_endpoint(websocket: WebSocket):
    await gesture_manager.connect(websocket)
    try:
        while True:
            data = await websocket.receive_text()
            frame_data = json.loads(data)
            
            # 프레임 처리
            result = await gesture_manager.process_frame(frame_data.get("frame"))
            
            # 결과 전송
            await websocket.send_json(result)
            
    except WebSocketDisconnect:
        gesture_manager.disconnect(websocket)

@router.post("/recognize")
async def recognize_gesture(image_data: Dict[str, str]):
    """단일 이미지에서 제스처 인식"""
    # TODO: 구현
    return {
        "gesture": "pointing",
        "confidence": 0.95,
        "action": "select_date"
    }