#!/usr/bin/env python3
"""
AgentHub 核心模块
"""

from typing import Dict, List, Optional
import json

class AgentHub:
    """AI Agent 中心化管理器"""
    
    def __init__(self):
        self.agents: Dict[str, dict] = {}
        self.frameworks: List[str] = []
    
    def add_agent(self, name: str, framework: str, config: dict):
        """添加一个 Agent"""
        self.agents[name] = {
            "framework": framework,
            "config": config,
            "status": "stopped"
        }
    
    def start_agent(self, name: str):
        """启动 Agent"""
        if name in self.agents:
            self.agents[name]["status"] = "running"
            return True
        return False
    
    def stop_agent(self, name: str):
        """停止 Agent"""
        if name in self.agents:
            self.agents[name]["status"] = "stopped"
            return True
        return False
    
    def list_agents(self) -> List[dict]:
        """列出所有 Agent"""
        return [
            {"name": name, **info}
            for name, info in self.agents.items()
        ]

# 全局实例
hub = AgentHub()
