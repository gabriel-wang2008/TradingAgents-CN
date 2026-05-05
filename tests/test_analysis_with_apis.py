# -*- coding: utf-8 -*-
"""
测试在完整分析中使用Google和Reddit API
"""

import os
import sys
from pathlib import Path
from dotenv import load_dotenv
import pytest

# 添加项目根目录到Python路径
project_root = Path(__file__).parent
sys.path.insert(0, str(project_root))

# 加载环境变量
load_dotenv(project_root / ".env", override=True)


@pytest.mark.skipif(
    not os.getenv("DASHSCOPE_API_KEY"),
    reason="DASHSCOPE_API_KEY not configured"
)
@pytest.mark.integration
def test_news_analyst_with_google():
    """测试新闻分析师使用Google工具"""
    from tradingagents.agents.analysts.news_analyst import create_news_analyst
    from tradingagents.agents.utils.agent_utils import Toolkit
    from tradingagents.llm_adapters import ChatDashScopeOpenAI
    from tradingagents.default_config import DEFAULT_CONFIG
    from tradingagents.agents.utils.agent_states import AgentState
    from langchain_core.messages import HumanMessage

    # 创建配置
    config = DEFAULT_CONFIG.copy()
    config["online_tools"] = True
    config["llm_provider"] = "dashscope"

    # 创建LLM和工具包
    llm = ChatDashScopeOpenAI(model="qwen-plus", temperature=0.1)
    toolkit = Toolkit(config=config)

    # 创建新闻分析师
    news_analyst = create_news_analyst(llm, toolkit)

    # 创建测试状态
    test_state = {
        "messages": [HumanMessage(content="分析AAPL的新闻情况")],
        "company_of_interest": "AAPL",
        "trade_date": "2025-06-27"
    }

    # 执行分析
    result = news_analyst(test_state)

    # 验证结果
    assert result is not None, "新闻分析应返回结果"
    assert "news_report" in result, "结果应包含news_report字段"

    news_report = result["news_report"]
    assert news_report is not None, "news_report不应为None"
    assert len(news_report) > 0, "news_report应包含内容"


@pytest.mark.skipif(
    not os.getenv("DASHSCOPE_API_KEY"),
    reason="DASHSCOPE_API_KEY not configured"
)
@pytest.mark.integration
def test_social_analyst_with_reddit():
    """测试社交媒体分析师使用Reddit工具"""
    from tradingagents.agents.analysts.social_media_analyst import create_social_media_analyst
    from tradingagents.agents.utils.agent_utils import Toolkit
    from tradingagents.llm_adapters import ChatDashScopeOpenAI
    from tradingagents.default_config import DEFAULT_CONFIG
    from langchain_core.messages import HumanMessage

    # 创建配置
    config = DEFAULT_CONFIG.copy()
    config["online_tools"] = True
    config["llm_provider"] = "dashscope"

    # 创建LLM和工具包
    llm = ChatDashScopeOpenAI(model="qwen-plus", temperature=0.1)
    toolkit = Toolkit(config=config)

    # 创建社交媒体分析师
    social_analyst = create_social_media_analyst(llm, toolkit)

    # 创建测试状态
    test_state = {
        "messages": [HumanMessage(content="分析AAPL的社交媒体情绪")],
        "company_of_interest": "AAPL",
        "trade_date": "2025-06-27"
    }

    # 执行分析
    result = social_analyst(test_state)

    # 验证结果
    assert result is not None, "社交媒体分析应返回结果"
    assert "sentiment_report" in result, "结果应包含sentiment_report字段"

    sentiment_report = result["sentiment_report"]
    assert sentiment_report is not None, "sentiment_report不应为None"
    assert len(sentiment_report) > 0, "sentiment_report应包含内容"


def main():
    """主测试函数"""
    print("API Tools in Analysis Test")
    print("=" * 70)

    # 检查环境变量
    dashscope_key = os.getenv("DASHSCOPE_API_KEY")
    google_key = os.getenv("GOOGLE_API_KEY")
    reddit_id = os.getenv("REDDIT_CLIENT_ID")

    if not dashscope_key:
        print("DASHSCOPE_API_KEY not configured, skipping tests")
        return

    print("API Key Status:")
    print(f"   DashScope: Configured")
    print(f"   Google: {'Configured' if google_key else 'Not configured'}")
    print(f"   Reddit: {'Configured' if reddit_id else 'Not configured'}")

    # 使用pytest运行
    import subprocess
    result = subprocess.run([
        sys.executable, "-m", "pytest",
        __file__, "-v", "-m", "integration"
    ], cwd=project_root)

    return result.returncode == 0


if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)
