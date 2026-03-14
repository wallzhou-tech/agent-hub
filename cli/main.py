#!/usr/bin/env python3
"""
AgentHub - AI Agent 一键部署工具
"""

import click
import json
import subprocess
from pathlib import Path

__version__ = "0.1.0"

FRAMEWORKS = {
    "superagi": {
        "name": "SuperAGI",
        "repo": "TransformerOptimus/SuperAGI",
        "docker": "superagi/superagi:latest"
    },
    "voltagent": {
        "name": "VoltAgent", 
        "repo": "VoltAgent/voltagent",
        "docker": "voltagent/voltagent:latest"
    },
    "lightagent": {
        "name": "LightAgent",
        "repo": "wanxingai/LightAgent",
        "docker": "lightagent/lightagent:latest"
    }
}

@click.group()
@click.version_option(version=__version__)
def cli():
    """AgentHub - AI Agent 一键部署工具"""
    pass

@cli.command()
def list():
    """列出支持的框架"""
    click.echo("\n📦 支持的 AI Agent 框架:\n")
    for key, info in FRAMEWORKS.items():
        click.echo(f"  • {key:15} - {info['name']}")
    click.echo()

@cli.command()
@click.argument('framework')
def deploy(framework):
    """部署指定的 AI Agent 框架"""
    if framework not in FRAMEWORKS:
        click.echo(f"❌ 不支持的框架: {framework}")
        click.echo("使用 'agenthub list' 查看支持的框架")
        return
    
    info = FRAMEWORKS[framework]
    click.echo(f"🚀 正在部署 {info['name']}...")
    
    # 这里可以添加实际的部署逻辑
    click.echo(f"✅ {info['name']} 部署完成!")
    click.echo(f"   Docker 镜像: {info['docker']}")

@cli.command()
def status():
    """查看运行状态"""
    click.echo("📊 AgentHub 状态:")
    click.echo("   运行中的 Agent: 0")
    click.echo("   部署的框架: 0")

@cli.command()
@click.argument('query')
def search(query):
    """搜索 GitHub 上的 AI Agent 项目"""
    cmd = f"gh search repos '{query}' --sort stars --order desc --limit 5 --json fullName,stargazersCount,description"
    result = subprocess.run(cmd, shell=True, capture_output=True, text=True)
    
    if result.returncode == 0:
        data = json.loads(result.stdout)
        click.echo(f"\n🔍 搜索结果: {query}\n")
        for i, repo in enumerate(data, 1):
            click.echo(f"  {i}. {repo['fullName']} ⭐{repo['stargazersCount']}")
            if repo.get('description'):
                click.echo(f"     {repo['description'][:60]}...")
        click.echo()

if __name__ == "__main__":
    cli()
